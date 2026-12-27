import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
OVERLAY = ROOT / "docker-compose.zorin-audio.yml"


def test_chatterbox_overlay_preserves_inactive_profile_defaults():
    source = OVERLAY.read_text(encoding="utf-8")
    for service, variable in (("chatterbox-nano", "ZORIN_CHATTERBOX_NANO_IMAGE"),
                              ("chatterbox-tts", "ZORIN_CHATTERBOX_TURBO_IMAGE")):
        block = re.split(r"\n  \S", source.split(f"  {service}:\n", 1)[1], maxsplit=1)[0]
        assert f"${{{variable}:-" in block
        assert "build: !reset null" in block
        assert "pull_policy: never" in block


def test_compose_merge_uses_explicit_images_without_build(tmp_path):
    if not shutil.which("docker"):
        pytest.skip("Docker CLI unavailable")
    # Synthetic base avoids reading the workstation's .env or service settings.
    base = tmp_path / "base.yml"
    base.write_text("services:\n  chatterbox-nano:\n    image: example/nano:old\n"
                    "    build: .\n  chatterbox-tts:\n    image: example/turbo:old\n"
                    "    build: .\n", encoding="utf-8")
    env_file = tmp_path / "empty.env"
    env_file.write_text("", encoding="utf-8")
    allowed = {"PATH", "SYSTEMROOT", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA",
               "PROGRAMFILES", "PROGRAMDATA"}
    env = {k: v for k, v in os.environ.items() if k.upper() in allowed}
    env.update(ZORIN_CHATTERBOX_NANO_IMAGE="local/nano:approved",
               ZORIN_CHATTERBOX_TURBO_IMAGE="local/turbo:approved")
    command = ["docker", "compose", "--env-file", str(env_file), "-f", str(base),
               "-f", str(OVERLAY), "config", "--format", "json"]
    result = subprocess.run(command, cwd=tmp_path, env=env, capture_output=True, text=True)
    if result.returncode and "is not a docker command" in result.stderr:
        pytest.skip("Docker Compose unavailable")
    assert result.returncode == 0, "Compose configuration failed"
    services = json.loads(result.stdout)["services"]
    for service, image in (("chatterbox-nano", "local/nano:approved"),
                           ("chatterbox-tts", "local/turbo:approved")):
        assert services[service]["image"] == image
        assert services[service]["pull_policy"] == "never"
        assert "build" not in services[service]
    del env["ZORIN_CHATTERBOX_TURBO_IMAGE"]
    missing = subprocess.run(command, cwd=tmp_path, env=env, capture_output=True, text=True)
    assert missing.returncode == 0
    assert json.loads(missing.stdout)["services"]["chatterbox-tts"]["pull_policy"] == "never"

    # Exercise the tracked stack merge as well, without reading local env files.
    env["ZORIN_CHATTERBOX_TURBO_IMAGE"] = "local/turbo:approved"
    stack = ["docker", "compose", "--env-file", str(env_file)]
    for file in (ROOT / "docker-compose.yml", ROOT / "docker-compose.override.yml", OVERLAY):
        stack.extend(("-f", str(file)))
    stack.extend(("--profile", "*", "config", "--no-env-resolution", "--format", "json"))
    merged = subprocess.run(stack, cwd=tmp_path, env=env, capture_output=True, text=True)
    assert merged.returncode == 0, "Tracked Compose merge failed"
    services = json.loads(merged.stdout)["services"]
    for service, image in (("chatterbox-nano", "local/nano:approved"),
                           ("chatterbox-tts", "local/turbo:approved")):
        assert services[service]["image"] == image
        assert services[service]["pull_policy"] == "never"
        assert "build" not in services[service]


def test_preflight_checks_only_selected_engine():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from preflight_chatterbox_image import preflight

    image = "sha256:" + "a" * 64

    def reader(args, data=None):
        if data is not None:
            assert "ZORIN_CHATTERBOX_NANO_IMAGE" in data
            assert "ZORIN_CHATTERBOX_TURBO_IMAGE" not in data
            return json.dumps({"services": {"probe": {"labels": {"present": "true"}}}})
        if args[:3] == ["docker", "image", "inspect"]:
            return image
        return json.dumps({"services": {"chatterbox-nano": {
            "image": "local/nano:test", "pull_policy": "never"}}})

    preflight(ROOT, "chatterbox-nano", image, reader)
    with pytest.raises(ValueError):
        preflight(ROOT, "chatterbox-nano", "sha256:" + "b" * 64, reader)

    def absent(args, data=None):
        return json.dumps({"services": {"probe": {"labels": {"present": ""}}}})

    with pytest.raises(ValueError):
        preflight(ROOT, "chatterbox-nano", image, absent)

    def pulls(args, data=None):
        if data is not None:
            return reader(args, data)
        return json.dumps({"services": {"chatterbox-nano": {
            "image": "local/nano:test", "pull_policy": "always"}}})

    with pytest.raises(ValueError):
        preflight(ROOT, "chatterbox-nano", image, pulls)

def test_preflight_with_compose_interpolation(tmp_path, monkeypatch):
    if not shutil.which("docker"):
        pytest.skip("Docker CLI unavailable")
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from preflight_chatterbox_image import preflight, read_command

    for name in ("ZORIN_CHATTERBOX_NANO_IMAGE", "ZORIN_CHATTERBOX_TURBO_IMAGE",
                 "COMPOSE_FILE", "COMPOSE_ENV_FILES"):
        monkeypatch.delenv(name, raising=False)
    (tmp_path / "docker-compose.yml").write_text(
        "services:\n  chatterbox-nano:\n    image: example/nano:old\n"
        "    build: .\n  chatterbox-tts:\n    image: example/turbo:old\n"
        "    build: .\n", encoding="utf-8")
    (tmp_path / "docker-compose.override.yml").write_text("services: {}\n", encoding="utf-8")
    shutil.copyfile(OVERLAY, tmp_path / OVERLAY.name)
    (tmp_path / ".env").write_text("ZORIN_CHATTERBOX_NANO_IMAGE=local/nano:test\n", encoding="utf-8")
    image = "sha256:" + "a" * 64

    def read(args, data=None):
        if args[:3] == ["docker", "image", "inspect"]:
            assert args[-1] == "local/nano:test"
            return image
        return read_command(args, data)

    preflight(tmp_path, "chatterbox-nano", image, read)
    with pytest.raises(ValueError):
        preflight(tmp_path, "chatterbox-tts", image, read)

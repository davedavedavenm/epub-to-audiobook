import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
OVERLAY = ROOT / "docker-compose.zorin-audio.yml"


def test_chatterbox_overlay_requires_explicit_images():
    source = OVERLAY.read_text(encoding="utf-8")
    for service, variable in (("chatterbox-nano", "ZORIN_CHATTERBOX_NANO_IMAGE"),
                              ("chatterbox-tts", "ZORIN_CHATTERBOX_TURBO_IMAGE")):
        block = re.split(r"\n  \S", source.split(f"  {service}:\n", 1)[1], maxsplit=1)[0]
        assert f"${{{variable}:?" in block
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
    assert missing.returncode != 0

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

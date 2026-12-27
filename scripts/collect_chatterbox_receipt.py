"""Collect only image IDs and allowlisted package versions from a running engine."""

import argparse
import json
import subprocess

from check_chatterbox_image import IMAGE_ID, REQUIRED_PACKAGES

CONTAINERS = ("chatterbox-tts", "chatterbox-nano")


def docker_output(args):
    # Never emit Docker errors or full inspect output, which can contain secrets.
    result = subprocess.run(["docker", *args], capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError("Docker read failed")
    return result.stdout.strip()


def collect(container, run=docker_output):
    if container not in CONTAINERS:
        raise ValueError("Unsupported container")
    inspect = ["container", "inspect", "--format", "{{.Image}}", container]
    image = run(inspect)
    if not IMAGE_ID.fullmatch(image):
        raise RuntimeError("Invalid container image ID")
    inspected = run(["image", "inspect", "--format", "{{.Id}}", image])
    code = (
        "import importlib.metadata as m,json\n"
        "def version(n):\n"
        "    try: return m.version(n)\n"
        "    except m.PackageNotFoundError: return None\n"
        f"print(json.dumps({{n:version(n) for n in {tuple(REQUIRED_PACKAGES)!r}}}))"
    )
    packages = json.loads(run(["exec", container, "python", "-c", code]))
    if run(inspect) != image:
        raise RuntimeError("Container image changed during collection")
    if not isinstance(packages, dict):
        raise RuntimeError("Invalid package evidence")
    return {"container_image_id": image, "inspected_image_id": inspected,
            "packages": {name: packages.get(name) for name in REQUIRED_PACKAGES}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("container", choices=CONTAINERS)
    args = parser.parse_args()
    try:
        print(json.dumps(collect(args.container), indent=2))
    except (OSError, ValueError, RuntimeError):
        parser.exit(1, "Could not collect a complete sanitized receipt.\n")


if __name__ == "__main__":
    main()

"""Check one explicitly selected Zorin Chatterbox image before a release."""

import argparse
import json
import subprocess
from pathlib import Path

from check_chatterbox_image import IMAGE_ID

VARIABLES = {
    "chatterbox-nano": "ZORIN_CHATTERBOX_NANO_IMAGE",
    "chatterbox-tts": "ZORIN_CHATTERBOX_TURBO_IMAGE",
}


def read_command(args, data=None):
    result = subprocess.run(args, input=data, capture_output=True, text=True, check=False)
    if result.returncode:
        raise ValueError("Configuration or image inspection failed")
    return result.stdout.strip()


def preflight(root, service, expected, read=read_command):
    if service not in VARIABLES or not IMAGE_ID.fullmatch(expected):
        raise ValueError("Select a Chatterbox service and full approved image ID")
    root = Path(root).resolve()
    variable = VARIABLES[service]
    # Compose resolves its normal environment. Only a presence flag is emitted.
    probe = ('services:\n  probe:\n    image: busybox\n    labels:\n'
             '      present: "${' + variable + ':+true}"\n')
    prefix = ["docker", "compose", "--project-directory", str(root)]
    flags = json.loads(read(prefix + ["-f", "-", "config", "--no-env-resolution",
                                      "--format", "json"], probe))
    if flags["services"]["probe"]["labels"].get("present") != "true":
        raise ValueError("Selected image variable is missing")
    files = ["docker-compose.yml", "docker-compose.override.yml",
             "docker-compose.zorin-audio.yml"]
    args = prefix[:]
    for file in files:
        args.extend(["-f", str(root / file)])
    args.extend(["--profile", "*", "config", "--no-env-resolution", "--format", "json"])
    config = json.loads(read(args))["services"][service]
    if config.get("build") or config.get("pull_policy") != "never":
        raise ValueError("Selected service can build or pull")
    actual = read(["docker", "image", "inspect", "--format", "{{.Id}}", config["image"]])
    if actual != expected:
        raise ValueError("Selected image differs from the approved image ID")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--service", choices=VARIABLES, required=True)
    parser.add_argument("--expected-image", required=True)
    args = parser.parse_args()
    try:
        preflight(args.root, args.service, args.expected_image)
    except (ValueError, KeyError, OSError, TypeError):
        parser.exit(1, "Chatterbox preflight failed. Check the approved receipt and selection.\n")
    print("Selected Chatterbox image matches the approved local ID.")


if __name__ == "__main__":
    main()

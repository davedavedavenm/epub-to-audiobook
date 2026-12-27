"""Check a sanitized, offline Chatterbox image receipt. No Docker access."""

import argparse
import json
import re
from pathlib import Path

IMAGE_ID = re.compile(r"sha256:[0-9a-f]{64}\Z")
REQUIRED_PACKAGES = {
    "chatterbox-tts": "0.1.7+homelab.1",
    "fastapi": "0.168.1",
    "starlette": "1.10.0",
    "opentelemetry-api": "1.46.1",
    "gradio": "6.15.1",
    "gradio-client": "2.5.0",
    "hf-gradio": "0.4.1",
}


def check_receipt(receipt, expected_image):
    """Return failures. Image identity and package evidence are both required."""
    errors = []
    if not isinstance(expected_image, str) or not IMAGE_ID.fullmatch(expected_image):
        errors.append("expected image must be a full sha256 image ID")
    if not isinstance(receipt, dict):
        return errors + ["receipt must be an object"]
    for key in ("container_image_id", "inspected_image_id"):
        value = receipt.get(key)
        if not isinstance(value, str) or not IMAGE_ID.fullmatch(value):
            errors.append(f"{key} is missing or invalid")
        elif value != expected_image:
            errors.append(f"{key} differs from the expected image")
    packages = receipt.get("packages")
    if not isinstance(packages, dict):
        errors.append("package evidence is missing")
    else:
        for name, version in REQUIRED_PACKAGES.items():
            if packages.get(name) != version:
                errors.append(f"{name} does not match the recorded patched version")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--expected-image", required=True)
    args = parser.parse_args()
    try:
        receipt = json.loads(args.receipt.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        parser.exit(2, "Cannot read a valid JSON receipt.\n")
    errors = check_receipt(receipt, args.expected_image)
    if errors:
        for error in errors:
            print(error)
        return 1
    print("Image identity and recorded package versions match.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

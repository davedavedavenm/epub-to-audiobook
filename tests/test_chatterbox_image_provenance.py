import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_chatterbox_image import REQUIRED_PACKAGES, check_receipt  # noqa: E402
from collect_chatterbox_receipt import collect  # noqa: E402

IMAGE = "sha256:" + "a" * 64


def receipt():
    return {"container_image_id": IMAGE, "inspected_image_id": IMAGE,
            "packages": REQUIRED_PACKAGES.copy()}


def test_receipt_requires_matching_identity_and_all_packages():
    assert check_receipt(receipt(), IMAGE) == []
    data = receipt()
    data["container_image_id"] = "sha256:" + "b" * 64
    data["packages"]["starlette"] = "0.1"
    assert len(check_receipt(data, IMAGE)) == 2


def test_incomplete_or_malformed_receipts_fail_closed():
    assert check_receipt({}, IMAGE)
    assert check_receipt(None, IMAGE)
    assert check_receipt(receipt(), "latest")
    data = receipt()
    del data["packages"]["gradio"]
    assert check_receipt(data, IMAGE)


def test_collector_uses_selected_fields_and_detects_replacement():
    import json
    import pytest

    calls = []

    def run(args):
        calls.append(args)
        return json.dumps(REQUIRED_PACKAGES) if args[0] == "exec" else IMAGE

    assert check_receipt(collect("chatterbox-nano", run), IMAGE) == []
    assert all("{{json .}}" not in args for args in calls)

    def changed(args):
        value = run(args)
        return "sha256:" + "b" * 64 if len(calls) == 4 else value

    calls.clear()
    with pytest.raises(RuntimeError):
        collect("chatterbox-nano", changed)
    with pytest.raises(ValueError):
        collect("other", run)

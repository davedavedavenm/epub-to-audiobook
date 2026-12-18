import io
import os
import sys
from pathlib import Path

import pytest

if sys.platform != "linux":
    pytest.skip("Linux strace and owner-checked cache paths", allow_module_level=True)

from scripts import audio_first_speech_files as profile


def test_select_keeps_observed_runtime_reads_with_elided_buffers():
    trace = io.BytesIO(b"\n".join([
        b'[pid 456] 1.100 read(8</packages/mod/__pycache__/a.pyc>, ""..., 513) = 512',
        b'[pid 456] 1.101 pread64(9</packages/mod/z.py>, ""..., 15, 2) = 15',
        b'[pid 456] 1.102 read(9</packages/a.dist-info/METADATA>, ""..., 7) = 7',
        b'[pid 456] 1.110 read(8</packages/mod/__pycache__/a.pyc>, ""..., 513) = 512',
        b'[pid 456] 1.112 read(8</packages/mod/empty.py>, "", 4) = 0',
        b'[pid 456] 1.113 read(8</packages/../outside.py>, ""..., 10) = 10',
        b'[pid 456] 1.114 read(8</packages-other/excluded.py>, ""..., 10) = 10',
        b'[pid 456] 1.115 read(8</packages/libbig.so>, ""..., 512) = 512',
        b'[pid 456] 1.116 read(8</packages/printed.py>, "buffer included", 17) = 17',
    ]))
    assert profile.select(trace, Path("/packages")) == [
        "/packages/a.dist-info/METADATA", "/packages/mod/__pycache__/a.pyc", "/packages/mod/z.py",
    ]


def test_select_refuses_over_budget_trace(monkeypatch):
    monkeypatch.setattr(profile, "MAX_TRACE_BYTES", 8)
    with pytest.raises(ValueError, match="input budget"):
        profile.select(io.BytesIO(b"not a trace"), Path("/packages"))


def test_build_manifest_checks_scope_budget_and_owner(tmp_path, monkeypatch):
    root = tmp_path / "packages"
    root.mkdir()
    runtime = root / "one.py"
    runtime.write_text("fixture")
    manifest = profile.build_manifest([str(runtime), str(runtime)], root, profile.PAGE_SIZE)
    assert manifest == {"page_size": profile.PAGE_SIZE, "files": {
        str(runtime): {"size": 7, "uid": os.geteuid(), "ranges": [[0, 1]]},
    }}
    with pytest.raises(ValueError, match="page-rounded manifest budget"):
        profile.build_manifest([str(runtime)], root, profile.PAGE_SIZE - 1)

    outside = tmp_path / "outside.py"
    outside.write_text("fixture")
    link = root / "linked.py"
    link.symlink_to(outside)
    with pytest.raises(ValueError, match="Unexpected runtime path"):
        profile.build_manifest([str(link)], root, profile.PAGE_SIZE)

    uid = os.geteuid()
    monkeypatch.setattr(profile.os, "geteuid", lambda: uid + 1)
    with pytest.raises(ValueError, match="owned by the current user"):
        profile.build_manifest([str(runtime)], root, profile.PAGE_SIZE)

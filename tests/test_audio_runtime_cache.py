import mmap
import os
import sys

import pytest

if sys.platform != "linux":
    pytest.skip("Linux page-cache interfaces", allow_module_level=True)

from scripts import audio_runtime_cache as cache


def test_missing_ranges_use_only_selected_pages_and_bound_reads():
    page = cache.PAGE
    count = cache.REQUEST_PAGES + 2
    size = (count + 3) * page - 17
    resident = b"\x01\x00\x00" + bytes(count)
    assert list(cache.missing_ranges(resident, [(0, 2), (3, count + 3)], size)) == [
        (page, page),
        (3 * page, cache.MIB),
        (3 * page + cache.MIB, 2 * page - 17),
    ]


def test_captures_real_present_file_pages_without_reading_other_files(tmp_path):
    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(cache.PAGE + 17))
    with file.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_COPY) as mapped:
        assert mapped[0] == 0
        files = cache.capture(os.getpid(), [tmp_path])
        assert set(files) == {str(file)}
        assert files[str(file)]["ranges"][0][0] == 0
        assert len(cache.current_residency(stream.fileno(), cache.PAGE + 17)) == 2


def test_manifest_rejects_wrong_owner_and_overlap(tmp_path):
    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(2 * cache.PAGE))
    files = {str(file): {"size": 2 * cache.PAGE, "uid": os.geteuid() + 1, "ranges": [(0, 1)]}}
    with pytest.raises(PermissionError, match="exact owner"):
        cache.inspect_files(files, [tmp_path], False, 0, 0)
    with pytest.raises(ValueError, match="nonoverlapping"):
        cache.valid_ranges([(0, 2), (1, 2)], 2 * cache.PAGE)

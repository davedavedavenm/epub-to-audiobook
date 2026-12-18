import copy
import json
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


def test_snapshot_and_compare_detect_pages_traded_at_equal_missing_bytes(tmp_path, monkeypatch, capsys):
    page = cache.PAGE
    library = tmp_path / "runtime.so"
    library.write_bytes(bytes(3 * page))
    checkpoint = tmp_path / "checkpoint"
    checkpoint.write_bytes(bytes(page + 17))

    def fail_io(*_args):
        pytest.fail("A residency snapshot must not read or prefetch file contents")

    monkeypatch.setattr(cache.os, "pread", fail_io)
    monkeypatch.setattr(cache.os, "posix_fadvise", fail_io)
    # Filename order is checkpoint then library. The checkpoint's partial page
    # stays missing while two full library pages trade places in the cache.
    vectors = iter([b"\x00\x00", b"\x00\x01\x01", b"\x01\x00", b"\x01\x00\x01"])
    monkeypatch.setattr(cache, "current_residency", lambda *_args: next(vectors))
    receipts = []
    for phase in ["before", "after"]:
        monkeypatch.setattr(sys, "argv", ["cache", "snapshot", "--root", str(tmp_path),
                                         "--full-file", str(checkpoint), "--full-file", str(library)])
        cache.main()
        receipt = tmp_path / f"{phase}.json"
        receipt.write_text(capsys.readouterr().out)
        receipts.append(str(receipt))

    monkeypatch.setattr(sys, "argv", ["cache", "compare", "--snapshots", *receipts])
    cache.main()
    assert json.loads(capsys.readouterr().out) == [
        {"file": str(checkpoint), "missing_before_bytes": page + 17, "missing_after_bytes": 17,
         "newly_resident_bytes": page, "newly_missing_bytes": 0},
        {"file": str(library), "missing_before_bytes": page, "missing_after_bytes": page,
         "newly_resident_bytes": page, "newly_missing_bytes": page},
    ]


@pytest.mark.parametrize("change,reason", [("boot", "same Linux boot"), ("order", "capture order"),
                                            ("identity", "identity or selection"), ("ranges", "identity or selection"),
                                            ("files", "files differ")])
def test_compare_refuses_unmatched_or_replaced_inputs(change, reason):
    before = {"format": cache.SNAPSHOT_FORMAT, "page_size": cache.PAGE, "boot_id": "test",
              "started_ns": 10, "finished_ns": 12,
              "files": {"/cache/runtime": {"identity": [1, 2, 0, cache.PAGE, 5, 6],
                                           "selected": [[0, 1]], "missing": [[0, cache.PAGE]]}}}
    after = copy.deepcopy(before)
    after.update(started_ns=13, finished_ns=15)
    if change == "boot":
        after["boot_id"] = "rebooted"
    elif change == "order":
        after["started_ns"] = 11
    elif change == "identity":
        after["files"]["/cache/runtime"]["identity"][1] += 1
    elif change == "ranges":
        after["files"]["/cache/runtime"]["selected"] = [[0, 2]]
    else:
        after["files"] = {}
    with pytest.raises(ValueError, match=reason):
        cache.compare_snapshots(before, after)


def test_snapshot_refuses_file_replaced_during_sampling(tmp_path, monkeypatch):
    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(cache.PAGE))
    replacement = tmp_path / "new.bin"
    replacement.write_bytes(bytes(cache.PAGE))
    files = {str(file): {"size": cache.PAGE, "uid": os.geteuid(), "ranges": [(0, 1)]}}

    def replace(*_args):
        replacement.replace(file)
        return b"\x00"

    monkeypatch.setattr(cache, "current_residency", replace)
    snapshot = {}
    with pytest.raises(RuntimeError, match="changed during snapshot"):
        cache.inspect_files(files, [tmp_path], False, 0, float("inf"), snapshot=snapshot)
    assert snapshot == {}


def test_snapshot_rejects_expired_deadline_without_sampling(tmp_path, monkeypatch):
    def fail_sampling(*_args):
        pytest.fail("Expired snapshot called mincore")

    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(cache.PAGE))
    files = {str(file): {"size": cache.PAGE, "uid": os.geteuid(), "ranges": [(0, 1)]}}
    monkeypatch.setattr(cache, "current_residency", fail_sampling)
    with pytest.raises(TimeoutError, match="snapshot deadline expired"):
        cache.inspect_files(files, [tmp_path], False, 0, 0, snapshot={})


def test_readahead_keeps_gaps_and_drains_bounded_windows(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from scripts import audio_runtime_readahead as ahead

    file = tmp_path / "runtime.bin"
    size = 3 * ahead.WINDOW_MAX + 17
    with file.open("wb") as stream:
        stream.truncate(size)
    spans = [(0, ahead.WINDOW_MAX), (2 * ahead.WINDOW_MAX, ahead.WINDOW_MAX + 17)]
    pace = 14 * cache.MIB
    state = SimpleNamespace(now=0.0, gate=False)
    outstanding = {}
    calls = []

    def sleep(seconds):
        state.now += seconds

    def gate(_deadline):
        state.gate = True

    def hint(_fd, offset, length, advice):
        assert advice == os.POSIX_FADV_WILLNEED
        assert state.gate and 0 < length <= ahead.HINT_MAX
        state.gate = False
        if calls:
            _, previous_length, previous_start = calls[-1]
            assert state.now >= previous_start + previous_length / pace - 1e-9
        calls.append((offset, length, state.now))
        outstanding[offset] = length
        assert sum(outstanding.values()) <= ahead.WINDOW_MAX

    def resident(_fd, offset, length):
        assert outstanding.pop(offset) == length
        return True

    monkeypatch.setattr(ahead, "time", SimpleNamespace(monotonic=lambda: state.now, sleep=sleep))
    monkeypatch.setattr(ahead.os, "posix_fadvise", hint)
    monkeypatch.setattr(ahead, "range_resident", resident)
    with file.open("rb") as stream:
        ahead.warm_pending(stream.fileno(), spans, 2 * ahead.WINDOW_MAX + 17, 2, gate, pace)

    assert not outstanding and calls[-1][:2] == (3 * ahead.WINDOW_MAX, 17)
    assert [(offset, length) for offset, length, _ in calls] == [
        (offset, min(ahead.HINT_MAX, first + length - offset))
        for first, length in spans
        for offset in range(first, first + length, ahead.HINT_MAX)
    ]


@pytest.mark.parametrize("case", ["budget", "pressure", "deadline"])
def test_readahead_refuses_before_issuing_hint(tmp_path, monkeypatch, case):
    from scripts import audio_runtime_readahead as ahead

    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(cache.PAGE))

    def unexpected(*_args):
        pytest.fail("Readahead was issued after a gate failed")

    def gate(_deadline):
        if case == "pressure":
            raise RuntimeError("pressure stop")

    monkeypatch.setattr(ahead.os, "posix_fadvise", unexpected)
    budget = 0 if case == "budget" else cache.PAGE
    deadline = 0 if case == "deadline" else ahead.time.monotonic() + 5
    expected = TimeoutError if case == "deadline" else RuntimeError
    with file.open("rb") as stream, pytest.raises(expected):
        ahead.warm_pending(stream.fileno(), [(0, cache.PAGE)], budget, deadline, gate, 14 * cache.MIB)


def test_unfulfilled_advice_expires_without_synchronous_retry(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from scripts import audio_runtime_readahead as ahead

    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(cache.PAGE))
    ticks = SimpleNamespace(now=0.0)
    issued = []

    def sleep(seconds):
        ticks.now += seconds

    def reject_read(*_args):
        pytest.fail("Readahead attempted a synchronous fallback")

    monkeypatch.setattr(ahead, "time", SimpleNamespace(monotonic=lambda: ticks.now, sleep=sleep))
    monkeypatch.setattr(ahead, "range_resident", lambda *_args: False)
    monkeypatch.setattr(ahead.os, "posix_fadvise", lambda *_fd_and_range: issued.append(1))
    monkeypatch.setattr(ahead.os, "pread", reject_read)
    with file.open("rb") as stream, pytest.raises(TimeoutError):
        ahead.warm_pending(stream.fileno(), [(0, cache.PAGE)], cache.PAGE, 0.07, lambda _: None, 14 * cache.MIB)
    assert issued == [1]


@pytest.mark.parametrize("mode", ["pread", "local-prefetch", "stdin-prefetch"])
def test_cache_warm_uses_selected_io_path(tmp_path, monkeypatch, capsys, mode):
    prefetch = mode != "pread"
    file = tmp_path / "runtime.bin"
    file.write_bytes(bytes(cache.PAGE + 17))
    sources = {str(file): {"size": cache.PAGE + 17, "uid": os.geteuid(), "ranges": [(1, 2)]}}
    residency = iter([b"\x01\x00", b"\x01\x01"])
    monkeypatch.setattr(cache, "current_residency", lambda *_args: next(residency))
    waits = []
    monkeypatch.setattr(cache, "wait_for_read", waits.append)
    monkeypatch.setattr(cache.time, "sleep", lambda _seconds: None)
    synchronous = []
    hinted = []
    original_run_path = cache.run_path

    def pread(_fd, length, offset):
        synchronous.append((offset, length))
        return bytes(length)

    def warm_pending(_fd, spans, budget, deadline, guard, pace):
        assert guard == waits.append
        assert budget == 17 and deadline == 100 and pace == 14 * cache.MIB
        hinted.extend(spans)

    def load_helper(path):
        if mode == "stdin-prefetch":
            assert path == "/diag-read.py"
        else:
            assert path.endswith("scripts/audio_runtime_readahead.py")
            original_run_path(path)
        return {"warm_pending": warm_pending}

    if mode == "stdin-prefetch":
        monkeypatch.setattr(cache, "__file__", "<stdin>")
    monkeypatch.setattr(cache.os, "pread", pread)
    monkeypatch.setattr(cache.os, "posix_fadvise", lambda *_args: None)
    monkeypatch.setattr(cache, "run_path", load_helper)
    cache.inspect_files(sources, [tmp_path], True, 17, 100, prefetch=prefetch)
    assert hinted == ([(cache.PAGE, 17)] if prefetch else [])
    assert synchronous == ([] if prefetch else [(cache.PAGE, 17)])
    assert waits == ([] if prefetch else [100])
    measured = "bytes_hinted" if prefetch else "bytes_read"
    assert f'"{measured}": 17' in capsys.readouterr().out

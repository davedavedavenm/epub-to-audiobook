from itertools import count
import json
import sys
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
from uuid import uuid4

import pytest

from scripts import audio_memory_evidence as evidence


@pytest.fixture
def linux_memory(tmp_path, monkeypatch):
    clock = count(step=1_000_000_000)
    monkeypatch.setattr(evidence, "time", SimpleNamespace(monotonic_ns=clock.__next__))
    proc, root = tmp_path / "proc", tmp_path / "cgroup"
    boot = proc / "sys/kernel/random/boot_id"
    boot.parent.mkdir(parents=True)
    boot.write_text(str(uuid4()))
    (proc / "meminfo").write_text(
        "MemAvailable: 4000 kB\nMemFree: 1600 kB\nSwapTotal: 2000 kB\nSwapFree: 500 kB\n"
    )
    (proc / "vmstat").write_text("pswpin 30\npswpout 50\n")
    (proc / "pressure").mkdir()
    for resource in ("memory", "io"):
        (proc / "pressure" / resource).write_text(
            "some avg10=0.12 avg60=0.23 avg300=0.01 total=500\n"
            "full avg10=0.02 avg60=0.03 avg300=0.00 total=50\n"
        )
    group = root / "system.slice/reverb.service"
    group.mkdir(parents=True)
    for filename, value in {
        "memory.current": "900",
        "memory.peak": "1100",
        "memory.swap.current": "200",
        "memory.swap.peak": "250",
        "memory.stat": "file 300\npgfault 7\nanon 500\n",
    }.items():
        (group / filename).write_text(value)
    return proc, root, group


def sample(linux_memory):
    proc, root, group = linux_memory
    return evidence.snapshot(proc, root, {"reverb": group.relative_to(root)})


def test_reports_net_changes_with_units_and_public_labels(linux_memory):
    proc, _, group = linux_memory
    before = sample(linux_memory)
    (proc / "vmstat").write_text("pswpout 57\n")
    (proc / "meminfo").write_text(
        "MemAvailable: 3900 kB\nMemFree: 1700 kB\nSwapTotal: 2000 kB\nSwapFree: 300 kB\n"
    )
    (proc / "pressure/memory").write_text("full avg10=0.06 avg60=0.03 avg300=0.00 total=105\n")
    (group / "memory.swap.current").write_text("170")
    (group / "memory.peak").write_text("1250")
    after = sample(linux_memory)
    report = evidence.compare(before, after)
    assert report["status"] == "ok"
    assert report["host"]["swap_out_pages"]["delta"] == 7
    assert report["host"]["mem_available_kib"]["delta"] == -100
    assert report["host"]["mem_free_kib"]["delta"] == 100
    assert report["host"]["swap_free_kib"]["delta"] == -200
    assert report["host"]["swap_total_kib"]["delta"] == 0
    assert before["host"]["swap_free_kib"] == 500
    assert report["host"]["pressure_total_us"]["memory"]["full"]["delta"] == 55
    assert before["host"]["pressure"]["memory"]["full"]["avg10"] == 0.02
    assert before["cgroups"]["reverb"]["metrics"]["anon_bytes"] == 500
    assert before["cgroups"]["reverb"]["metrics"]["file_bytes"] == 300
    assert report["cgroups"]["reverb"]["metrics"]["swap_bytes"]["delta"] == -30
    assert report["cgroups"]["reverb"]["metrics"]["peak_bytes"]["delta"] == 150
    assert str(group) not in json.dumps(before)


def test_regressing_counters_and_missing_metrics_are_not_zero(linux_memory):
    proc, _, group = linux_memory
    before = sample(linux_memory)
    # The original collector emitted schema 1 without a swap capacity reading.
    del before["host"]["swap_free_kib"]
    (proc / "vmstat").write_text("pswpout 1\n")
    (proc / "pressure/io").write_text("full avg10=0.01 avg60=0.00 avg300=0.00 total=1\n")
    (group / "memory.peak").write_text("1000")
    (group / "memory.swap.peak").unlink()
    report = evidence.compare(before, sample(linux_memory))
    decreased = {"status": "counter_decreased", "delta": None}
    unavailable = {"status": "unavailable", "delta": None}
    assert report["host"]["swap_out_pages"] == decreased
    assert report["host"]["swap_free_kib"] == unavailable
    assert report["host"]["pressure_total_us"]["io"]["full"] == decreased
    assert report["cgroups"]["reverb"]["metrics"]["peak_bytes"] == decreased
    assert report["cgroups"]["reverb"]["metrics"]["swap_peak_bytes"] == unavailable


def test_disappearing_and_replaced_cgroups_have_no_deltas(linux_memory):
    _, _, group = linux_memory
    before = sample(linux_memory)
    group.rename(group.with_name("previous.service"))
    disappeared = evidence.compare(before, sample(linux_memory))
    assert disappeared["cgroups"]["reverb"] == {"status": "incomplete", "sample_states": ["present", "missing"]}
    group.mkdir()
    (group / "memory.current").write_text("800")
    recreated = evidence.compare(before, sample(linux_memory))
    assert recreated["cgroups"]["reverb"] == {"status": "replaced"}


def test_cgroup_replacement_during_read_is_discarded(linux_memory, monkeypatch):
    _, _, group = linux_memory
    original_read = evidence.optional_text

    def replace_after_read(path):
        value = original_read(path)
        if path == group / "memory.stat":
            group.rename(group.with_name("previous.service"))
            group.mkdir()
        return value

    monkeypatch.setattr(evidence, "optional_text", replace_after_read)
    assert sample(linux_memory)["cgroups"]["reverb"] == {"state": "changed_during_sample"}


def test_wrong_boot_and_reversed_order_have_no_deltas(linux_memory):
    proc, _, _ = linux_memory
    before, after = sample(linux_memory), sample(linux_memory)
    with pytest.raises(ValueError, match="must follow"):
        evidence.compare(after, before)
    (proc / "sys/kernel/random/boot_id").write_text(str(uuid4()))
    report = evidence.compare(before, sample(linux_memory))
    assert report["status"] == "different_boot"
    assert "host" not in report
    assert "cgroups" not in report


@pytest.mark.parametrize("value", ["bad", "foo=/", "foo=relative", "foo=/../etc", "space name=/foo"])
def test_invalid_cgroup_selectors_are_rejected(value):
    with pytest.raises(ValueError, match="Expected --cgroup"):
        evidence.cgroup_selector(value)


def test_cgroup_selector_resolves_with_posix_path_rules():
    assert evidence.cgroup_selector("reverb=/system.slice/reverb.service") == (
        "reverb", PurePosixPath("system.slice/reverb.service"),
    )


@pytest.mark.skipif(sys.platform != "linux", reason="Linux symlink fixture")
def test_escaped_cgroup_selector_is_rejected(linux_memory, tmp_path):
    proc, root, _ = linux_memory
    (root / "outside").symlink_to(tmp_path, target_is_directory=True)
    with pytest.raises(ValueError, match="Cgroup selector resolved outside"):
        evidence.snapshot(proc, root, {"escaped": Path("outside")})

#!/usr/bin/env python3
"""Capture and compare read-only Linux memory evidence for audio maintenance."""

import argparse
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from uuid import UUID

SCHEMA = 1
HOST_MEMORY_FIELDS = {
    "mem_available_kib": "MemAvailable",
    "mem_free_kib": "MemFree",
    "swap_free_kib": "SwapFree",
    "swap_total_kib": "SwapTotal",
}
CGROUP_METRICS = {
    "current_bytes": "memory.current",
    "swap_bytes": "memory.swap.current",
    "peak_bytes": "memory.peak",
    "swap_peak_bytes": "memory.swap.peak",
}
PRESSURE_RESOURCES = ("memory", "io")
STALL_TYPES = ("some", "full")
AVERAGES = ("avg10", "avg60", "avg300")


def optional_text(path):
    try:
        return path.read_text()
    except (FileNotFoundError, PermissionError):
        return None


def selected_fields(text, names):
    values = {}
    for line in (text or "").splitlines():
        key, *fields = line.split()
        if key.rstrip(":") in names:
            values[key.rstrip(":")] = int(fields[0])
    return values


def pressure(text):
    result = {level: dict.fromkeys((*AVERAGES, "total_us")) for level in STALL_TYPES}
    for line in (text or "").splitlines():
        kind, *fields = line.split()
        if kind in result:
            values = dict(field.split("=", 1) for field in fields)
            result[kind] = {key: float(values[key]) for key in AVERAGES}
            result[kind]["total_us"] = int(values["total"])
    return result


def cgroup_selector(value):
    label, separator, name = value.partition("=")
    path = PurePosixPath(name)
    if (not separator or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", label)
            or path.anchor != "/" or path == PurePosixPath("/") or ".." in path.parts):
        raise ValueError("Expected --cgroup LABEL=/relative-to-cgroup-root with a non-root path")
    return label, path.relative_to("/")


def directory_id(path):
    info = path.stat()
    return [info.st_dev, info.st_ino]


def cgroup_snapshot(root, name):
    path = (root / name).resolve()
    if path == root or not path.is_relative_to(root):
        raise ValueError("Cgroup selector resolved outside a non-root cgroup")
    try:
        identity = directory_id(path)
        counters = {}
        for key, filename in CGROUP_METRICS.items():
            value = optional_text(path / filename)
            counters[key] = int(value) if value is not None else None
        stats = selected_fields(optional_text(path / "memory.stat"), ("anon", "file"))
        if (root / name).resolve() != path or directory_id(path) != identity:
            return {"state": "changed_during_sample"}
    except (FileNotFoundError, NotADirectoryError):
        return {"state": "missing"}
    except PermissionError:
        return {"state": "unavailable"}
    return {"state": "present", "identity": identity, "metrics": {
        **counters, "anon_bytes": stats.get("anon"), "file_bytes": stats.get("file"),
    }}


def snapshot(proc, cgroup_root, groups):
    root = cgroup_root.resolve()
    memory = selected_fields((proc / "meminfo").read_text(), HOST_MEMORY_FIELDS.values())
    return {
        "schema": SCHEMA,
        "boot_id": str(UUID((proc / "sys/kernel/random/boot_id").read_text().strip())),
        "time_utc": datetime.now(timezone.utc).isoformat(),
        "monotonic_ns": time.monotonic_ns(),
        "host": {
            "swap_out_pages": selected_fields((proc / "vmstat").read_text(), ("pswpout",)).get("pswpout"),
            **{label: memory.get(field) for label, field in HOST_MEMORY_FIELDS.items()},
            "pressure": {kind: pressure(optional_text(proc / "pressure" / kind)) for kind in PRESSURE_RESOURCES},
        },
        "cgroups": {label: cgroup_snapshot(root, path) for label, path in groups.items()},
    }


def delta(before, after, *, monotonic=False):
    if before is None or after is None:
        return {"status": "unavailable", "delta": None}
    if monotonic and after < before:
        return {"status": "counter_decreased", "delta": None}
    return {"status": "ok", "delta": after - before}


def cgroup_difference(before, after):
    states = [sample.get("state", "not_selected") for sample in (before, after)]
    if states != ["present", "present"]:
        return {"status": "incomplete", "sample_states": states}
    if before["identity"] != after["identity"]:
        return {"status": "replaced"}
    return {"status": "ok", "metrics": {
        key: delta(old, after["metrics"][key], monotonic=key in ("peak_bytes", "swap_peak_bytes"))
        for key, old in before["metrics"].items()
    }}


def compare(before, after):
    if any(sample["schema"] != SCHEMA for sample in (before, after)):
        raise ValueError("Unsupported snapshot schema")
    report = {"scope": "Observed net changes. These readings do not establish cause."}
    if before["boot_id"] != after["boot_id"]:
        return {**report, "status": "different_boot"}
    elapsed = after["monotonic_ns"] - before["monotonic_ns"]
    if elapsed <= 0:
        raise ValueError("The after snapshot must follow the before snapshot")
    old, new = (sample["host"] for sample in (before, after))
    old_pressure, new_pressure = old["pressure"], new["pressure"]
    old_groups, new_groups = (sample["cgroups"] for sample in (before, after))
    return {
        **report, "status": "ok", "elapsed_seconds": elapsed / 1e9,
        "host": {
            "swap_out_pages": delta(old["swap_out_pages"], new["swap_out_pages"], monotonic=True),
            **{label: delta(old.get(label), new.get(label)) for label in HOST_MEMORY_FIELDS},
            "pressure_total_us": {
                kind: {
                    level: delta(old_pressure[kind][level]["total_us"], new_pressure[kind][level]["total_us"],
                                 monotonic=True)
                    for level in STALL_TYPES
                }
                for kind in PRESSURE_RESOURCES
            },
        },
        "cgroups": {label: cgroup_difference(old_groups.get(label, {}), new_groups.get(label, {}))
                    for label in sorted(old_groups.keys() | new_groups.keys())},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    capture = modes.add_parser("snapshot")
    capture.add_argument("--cgroup", action="append", default=[], metavar="LABEL=/PATH")
    diff = modes.add_parser("compare")
    diff.add_argument("before", type=Path)
    diff.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        if args.mode == "snapshot":
            groups = dict(cgroup_selector(value) for value in args.cgroup)
            if len(groups) != len(args.cgroup):
                raise ValueError("Cgroup labels must be unique")
            result = snapshot(Path("/proc"), Path("/sys/fs/cgroup"), groups)
        else:
            result = compare(json.loads(args.before.read_text()), json.loads(args.after.read_text()))
    except (KeyError, OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

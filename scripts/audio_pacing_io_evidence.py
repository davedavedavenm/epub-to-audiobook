"""Pair speech-pacer decisions with monotonic, cgroup-scoped evidence."""

import argparse
import json
from pathlib import Path
import re
from time import monotonic_ns

MAX_RECEIPT = 2 * 1024**2
DEVICE_NUMBER = re.compile(r"[0-9]+:[0-9]+")
READ_COUNTERS = ("rbytes", "rios")


def sample(cgroup, measured_ns, host_full_us):
    """Use the timestamp and full PSI total already read by the supervisor."""
    start = monotonic_ns()
    identity = cgroup.stat()
    devices = {}
    seen = set()
    for line in (cgroup / "io.stat").read_text(encoding="ascii").splitlines():
        row = line.split()
        if not row:
            continue
        device, *items = row
        if not DEVICE_NUMBER.fullmatch(device) or device in seen:
            raise ValueError("Invalid or duplicate cgroup device identifier")
        seen.add(device)
        if not items:
            continue
        fields = dict(item.split("=", 1) for item in items)
        if len(fields) != len(items) or "" in fields or "" in fields.values():
            raise ValueError("Invalid or duplicate cgroup I/O field")
        if not all(re.fullmatch(r"[0-9]+", fields.get(key, "")) for key in READ_COUNTERS):
            raise ValueError("Missing or invalid cgroup read counters")
        devices[device] = {key: int(fields[key]) for key in READ_COUNTERS}
    if not devices:
        raise ValueError("No usable cgroup read counters")
    after = cgroup.stat()
    if (identity.st_dev, identity.st_ino) != (after.st_dev, after.st_ino):
        raise ValueError("Candidate cgroup identity changed during capture")
    return {
        "event": "sample",
        "ns": measured_ns,
        "host_full_us": host_full_us,
        "cgroup_id": [identity.st_dev, identity.st_ino],
        "read_begin_ns": start,
        "read_end_ns": monotonic_ns(),
        "devices": devices,
    }


def counter_delta(before, after):
    """Return absent evidence when a device or counter cannot be compared."""
    if before.keys() != after.keys() or not before:
        return None
    delta = {}
    for device, counters in before.items():
        if not DEVICE_NUMBER.fullmatch(device):
            raise ValueError("Invalid cgroup device identifier")
        current = after[device]
        if any(type(values.get(key)) is not int or values[key] < 0
               for values in (counters, current) for key in READ_COUNTERS):
            return None
        pair = {key: current[key] - counters[key] for key in READ_COUNTERS}
        if min(pair.values()) < 0:
            return None
        delta[device] = pair
    return delta


def classify(events):
    """Assume a single recorder and one candidate for a complete speech window."""
    if len(events) < 4 or events[0]["event"] != "request_start":
        raise ValueError("Need a request start, two samples and a terminal marker")
    terminal = events[-1]["event"]
    if terminal not in ("request_end", "guard_stop"):
        raise ValueError("Need a completed or guarded request interval")
    times = [row["ns"] for row in events]
    if any(type(ns) is not int or ns < 0 for ns in times):
        raise ValueError("Invalid monotonic timestamp")
    if any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError("Monotonic timestamps must be strictly increasing")

    state = "running"
    control = None
    crossed_control = False
    previous = None
    windows = []
    for event in events[1:-1]:
        kind = event["event"]
        if kind in ("pause_begin", "resume_begin"):
            expected = "running" if kind == "pause_begin" else "paused"
            if control or state != expected:
                raise ValueError("Unexpected control operation")
            control = kind.split("_", 1)[0]
            crossed_control = True
        elif kind in ("pause_ack", "resume_ack"):
            if control != kind.split("_", 1)[0]:
                raise ValueError("Unmatched control acknowledgement")
            state = "paused" if control == "pause" else "running"
            control = None
            crossed_control = True
        elif kind == "sample":
            if not event["ns"] <= event["read_begin_ns"] <= event["read_end_ns"] <= times[-1]:
                raise ValueError("Malformed sample timing")
            if previous is not None:
                elapsed_ns = event["ns"] - previous["ns"]
                delta_us = event["host_full_us"] - previous["host_full_us"]
                if delta_us < 0:
                    raise ValueError("Host PSI counter decreased")
                if event["cgroup_id"] != previous["cgroup_id"]:
                    raise ValueError("Candidate cgroup identity changed")
                windows.append({
                    "from_ns": previous["ns"] - times[0],
                    "to_ns": event["ns"] - times[0],
                    "state": "control_overlap" if crossed_control or control else state,
                    "host_full_delta_us": delta_us,
                    "host_full_share_pct": round(delta_us * 100_000 / elapsed_ns, 3),
                    "cgroup_io": counter_delta(previous["devices"], event["devices"]),
                    "io_snapshot_skew_ns": max(
                        previous["read_end_ns"] - previous["ns"], event["read_end_ns"] - event["ns"]
                    ),
                })
            crossed_control = bool(control)
            previous = event
        else:
            raise ValueError("Unrecognized recorder event")
    if not windows:
        raise ValueError("Need at least two comparable timestamps")
    return {
        "end": terminal,
        "observed_duration_ns": times[-1] - times[0],
        "control_in_flight_at_end": control,
        "windows": windows,
    }


def read_events(path):
    with path.open("rb") as stream:
        data = stream.read(MAX_RECEIPT + 1)
    if len(data) > MAX_RECEIPT:
        raise ValueError("Evidence exceeds its size bound")
    return [json.loads(line) for line in data.splitlines()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        result = classify(read_events(args.receipt))
    except (OSError, AttributeError, KeyError, TypeError, ValueError) as exc:
        parser.exit(1, f"Cannot establish a comparable speech interval ({type(exc).__name__}).\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

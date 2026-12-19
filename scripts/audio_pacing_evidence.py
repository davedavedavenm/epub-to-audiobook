#!/usr/bin/env python3
"""Summarize the first speech phase from three named, offline receipt logs."""

import argparse
from dataclasses import dataclass, field
from datetime import datetime, time
import json
from pathlib import Path
import re

MAX_LOG_BYTES = 2 * 1024**2
DAY = 86400
PSI = r"\d+\.\d{2}"
SAMPLE = re.compile(rf"full=({PSI}) some=({PSI}) memory=({PSI}) delta_us=\d+ peak={PSI} paused=(True|False)(?: (.*))?")
ACTION = re.compile(rf"(PAUSE|RESUME) I/O=({PSI})/({PSI})(?: delta_us=(\d+))?")
DEVICE = re.compile(r"(?:^| )((?:sd[a-z]+|nvme\d+n\d+|vd[a-z]+|mmcblk\d+)):read_sectors=(\d+),busy_ms=\d+")


@dataclass
class Row:
    second: int
    kind: str
    paused: bool
    pressure: tuple[str, ...]
    delta_us: int | None = None
    reads: dict[str, int] = field(default_factory=dict)


def timestamp(value):
    if not value.endswith("Z"):
        raise ValueError("Stage timestamps must use UTC")
    return datetime.fromisoformat(value[:-1] + "+00:00")


def stage_window(stages, stop):
    markers = [line.split(maxsplit=1) for line in stages.splitlines() if line.strip()]
    if not markers:
        raise ValueError("The stage log is empty")
    anchor = timestamp(markers[0][0])
    speech = [(stamp, label) for stamp, label in markers if label in ("speech", "speech-complete")]
    if not speech or speech[0][1] != "speech":
        raise ValueError("No first-speech marker was recorded")
    start = timestamp(speech[0][0])
    end = None
    kind = "last_pacer_record"
    if len(speech) > 1 and speech[1][1] == "speech-complete":
        end = timestamp(speech[1][0])
        kind = "speech_complete"
    if stop is not None:
        stop_lines = [line.strip() for line in stop.splitlines() if line.strip()]
        guard = timestamp(stop_lines[0]) if stop_lines else None
        if guard is None or guard < start:
            raise ValueError("Guard stop timestamp is missing or precedes first speech")
        if end is None or guard <= end:
            end, kind = guard, "guard_stop"
    if start < anchor or (end is not None and end <= start):
        raise ValueError("Inconsistent stage timestamps")
    midnight = anchor.replace(hour=0, minute=0, second=0, microsecond=0)
    return (start - midnight).total_seconds(), None if end is None else (end - midnight).total_seconds(), kind, anchor


def pace_rows(log, anchor):
    rows = []
    previous = None
    offset = 0
    for line in log.splitlines():
        clock, _, message = line.partition(" ")
        if not re.fullmatch(r"\d{2}:\d{2}:\d{2}", clock):
            continue
        tod = time.fromisoformat(clock)
        second = tod.hour * 3600 + tod.minute * 60 + tod.second
        if previous is None:
            base = anchor.hour * 3600 + anchor.minute * 60 + anchor.second
            offset = min((-DAY, 0, DAY), key=lambda shift: abs(second + shift - base))
        elif second < previous:
            if previous < DAY - 3600 or second >= 3600:
                raise ValueError("Pacer timestamps moved backwards outside midnight")
            offset += DAY
        previous = second
        if match := SAMPLE.fullmatch(message):
            full, some, mem, paused, extras = match.groups()
            reads = {name: int(sectors) for name, sectors in DEVICE.findall(extras or "")}
            rows.append(Row(second + offset, "sample", paused == "True", (full, some, mem), reads=reads))
        elif match := ACTION.fullmatch(message):
            kind, full, some, delta = match.groups()
            rows.append(Row(second + offset, kind, kind == "PAUSE", (full, some), int(delta) if delta else None))
        elif message.startswith(("full=", "PAUSE", "RESUME")):
            raise ValueError("Unrecognised pressure sample or pause action")
    if not rows:
        raise ValueError("No pacer observations were recorded")
    return rows


def pause_time(rows, start, end):
    state = None
    since = None
    paused = []
    covered = False
    for row in rows:
        if row.second > end:
            break
        if row.kind == "sample":
            if state is None:
                state, since = row.paused, row.second
                covered = row.second + 1 <= start
            elif state != row.paused:
                return None
        else:
            if state is None or state == row.paused:
                return None
            if state:
                paused.append((since, row.second))
            state, since = row.paused, row.second
    if not covered:
        return None
    if state:
        paused.append((since, None))

    def duration(start_adjustment, end_adjustment):
        return sum(max(0, min(end, last + end_adjustment if last is not None else end)
                       - max(start, first + start_adjustment)) for first, last in paused)

    expected = duration(0, 0)
    return {
        "paused_nominal_s": round(expected, 3),
        "unpaused_nominal_s": round(end - start - expected, 3),
        "paused_clock_resolution_bounds_s": [round(duration(1, 0), 3), round(min(end - start, duration(0, 1)), 3)],
    }


def host_reads(samples):
    if len(samples) < 2 or samples[0].second == samples[-1].second:
        return {}, "Insufficient in-window disk samples"
    devices = samples[0].reads.keys()
    if not devices or any(row.reads.keys() != devices for row in samples):
        return {}, "Missing disk counters or device list changed"
    if any(new.reads[key] < old.reads[key] for old, new in zip(samples, samples[1:]) for key in devices):
        return {}, "Disk counters decreased"
    return {key: (samples[-1].reads[key] - samples[0].reads[key]) * 512 for key in sorted(devices)}, None


def summarize(stages, pace, guard=None):
    start, end, kind, anchor = stage_window(stages, guard)
    rows = pace_rows(pace, anchor)
    observed_end = min(end, rows[-1].second) if end is not None else rows[-1].second
    if observed_end <= start:
        raise ValueError("The pacer log does not cover first speech")
    inside = [row for row in rows if start <= row.second and row.second + 1 <= observed_end]
    samples = [row for row in inside if row.kind == "sample"]
    pauses = [row for row in inside if row.kind == "PAUSE"]
    actions = [row for row in inside if row.kind != "sample"]
    pause = pause_time(rows, start, observed_end)
    reads, read_issue = host_reads(samples)
    return {
        "speech_end": kind,
        "phase_elapsed_s": None if end is None else round(end - start, 3),
        "observed_elapsed_s": round(observed_end - start, 3),
        "unobserved_tail_s": None if end is None else round(end - observed_end, 3),
        "pause_time": pause,
        "pause_time_unavailable_reason": None if pause else "Missing initial state or inconsistent pause events",
        "in_window_pauses": len(pauses),
        "pauses_below_1pct_full_io_with_delta_at_least_18ms": sum(
            float(row.pressure[0]) < 1 and (row.delta_us or 0) >= 18000 for row in pauses
        ),
        "in_window_samples": len(samples),
        "unchanged_displayed_pressure_sample_pairs": sum(a.pressure == b.pressure for a, b in zip(samples, samples[1:])),
        "unchanged_displayed_io_pause_pairs": sum(a.pressure == b.pressure for a, b in zip(pauses, pauses[1:])),
        "same_second_same_io_resume_pause_pairs": sum(
            a.kind == "RESUME" and b.kind == "PAUSE" and a.second == b.second and a.pressure == b.pressure
            for a, b in zip(actions, actions[1:])
        ),
        "host_read_bytes": reads,
        "host_read_unavailable_reason": read_issue,
        "disk_sample_offsets_s": [round(samples[0].second - start, 3), round(samples[-1].second - start, 3)] if reads else None,
        "max_sample_gap_s": max((b.second - a.second for a, b in zip(samples, samples[1:])), default=None),
    }


def read_log(path):
    with path.open("rb") as stream:
        data = stream.read(MAX_LOG_BYTES + 1)
    if len(data) > MAX_LOG_BYTES:
        raise ValueError("A receipt log exceeds the size limit")
    return data.decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stages", type=Path)
    parser.add_argument("pace", type=Path)
    parser.add_argument("--guard-stop", type=Path)
    args = parser.parse_args()
    try:
        result = summarize(read_log(args.stages), read_log(args.pace),
                           read_log(args.guard_stop) if args.guard_stop else None)
    except (OSError, ValueError):
        parser.exit(1, "Could not summarize the supplied receipt logs\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

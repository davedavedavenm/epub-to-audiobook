#!/usr/bin/env python3
"""Inspect, compare, or warm selected Linux audio files inside a guarded cgroup."""

import argparse
import ctypes
import json
import mmap
import os
import stat
import struct
import sys
import time
from pathlib import Path
from runpy import run_path

PAGE = mmap.PAGESIZE
MIB = 1024**2
REQUEST_PAGES = MIB // PAGE
PRESENT_FILE = (1 << 63) | (1 << 61)
SNAPSHOT_FORMAT = "audio-runtime-residency-v1"
BOOT_ID = Path("/proc/sys/kernel/random/boot_id")
LIBC = ctypes.CDLL(None, use_errno=True)
LIBC.mincore.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
LIBC.mincore.restype = ctypes.c_int


def runs(pages):
    """Group ordered page indexes into contiguous, half-open ranges."""
    first = end = 0
    for index in pages:
        if index != end:
            if end > first:
                yield first, end
            first = index
        end = index + 1
    if end > first:
        yield first, end


def under_roots(path, roots):
    return any(path.is_relative_to(root) for root in roots)


def capture(pid, roots):
    """Save offsets seen in file-backed mappings without reading file contents."""
    proc = Path(f"/proc/{pid}")
    maps = (proc / "maps").read_text().splitlines()
    files = {}
    with (proc / "pagemap").open("rb", buffering=0) as pagemap:
        for row in maps:
            fields = row.split(maxsplit=5)
            if len(fields) < 6 or not fields[5].startswith("/") or fields[5].endswith(" (deleted)"):
                continue
            address, _, offset, device, inode, name = fields
            path = Path(name).resolve(strict=True)
            if not under_roots(path, roots):
                continue
            meta = path.stat()
            major, minor = (int(part, 16) for part in device.split(":"))
            if (os.major(meta.st_dev), os.minor(meta.st_dev), meta.st_ino) != (major, minor, int(inode)):
                raise RuntimeError(f"Mapped identity changed for {path}")
            start, end = (int(part, 16) for part in address.split("-"))
            base = int(offset, 16) // PAGE
            entry = files.setdefault(str(path), {"size": meta.st_size, "uid": meta.st_uid, "pages": set()})
            count = min((end - start) // PAGE, (meta.st_size + PAGE - 1) // PAGE - base)
            for begin in range(0, count, 65536):
                length = min(65536, count - begin) * 8
                data = os.pread(pagemap.fileno(), length, (start // PAGE + begin) * 8)
                if len(data) != length:
                    raise RuntimeError("Process changed while reading the page map")
                entry["pages"].update(
                    base + begin + index for index, (flags,) in enumerate(struct.iter_unpack("=Q", data))
                    if flags & PRESENT_FILE == PRESENT_FILE
                )
    if (proc / "maps").read_text().splitlines() != maps:
        raise RuntimeError("Process mappings changed. Capture again during idle.")
    return {
        name: {"size": entry["size"], "uid": entry["uid"], "ranges": list(runs(sorted(entry["pages"])))}
        for name, entry in files.items() if entry["pages"]
    }


def current_residency(fd, size):
    with mmap.mmap(fd, size, access=mmap.ACCESS_COPY) as mapped:
        vector = (ctypes.c_ubyte * ((size + PAGE - 1) // PAGE))()
        address = ctypes.addressof(ctypes.c_char.from_buffer(mapped))
        if LIBC.mincore(address, size, vector):
            raise OSError(ctypes.get_errno(), "mincore")
    return bytes(vector)


def missing_ranges(vector, selected, size):
    for start, end in selected:
        for first, stop in runs(index for index in range(start, end) if not vector[index] & 1):
            for index in range(first, stop, REQUEST_PAGES):
                offset = index * PAGE
                yield offset, min(size, min(stop, index + REQUEST_PAGES) * PAGE) - offset


def pressure_ready():
    io_some, io_full = (float(row.split()[1].split("=")[1]) for row in Path("/proc/pressure/io").read_text().splitlines())
    memory_full = float(Path("/proc/pressure/memory").read_text().splitlines()[1].split()[1].split("=")[1])
    available = int(next(row.split()[1] for row in Path("/proc/meminfo").read_text().splitlines()
                         if row.startswith("MemAvailable:")))
    if io_full >= 3 or io_some >= 5 or memory_full >= 1 or available < 6 * 1024**2:
        raise RuntimeError("Host crossed the hard pressure or memory guard")
    return io_full <= 0.5 and io_some <= 2 and memory_full <= 0.5


def wait_for_read(deadline):
    while time.monotonic() < deadline:
        if pressure_ready():
            return
        time.sleep(0.25)
    raise TimeoutError("Warm deadline expired")


def valid_ranges(ranges, size):
    end = 0
    for first, stop in ranges:
        if not end <= first < stop <= (size + PAGE - 1) // PAGE:
            raise ValueError("Ranges must be ordered, nonoverlapping and inside the file")
        end = stop


def file_identity(meta):
    return [meta.st_dev, meta.st_ino, meta.st_uid, meta.st_size, meta.st_mtime_ns, meta.st_ctime_ns]


def inspect_files(files, roots, warm, budget, deadline, prefetch=False, snapshot=None):
    if prefetch:
        # stdin is the guarded container entry point; the helper is a verified read-only bind.
        helper = Path("/diag-read.py") if __file__ == "<stdin>" else Path(__file__).with_name(
            "audio_runtime_readahead.py"
        )
        warm_pending = run_path(str(helper))["warm_pending"]
    for name, entry in sorted(files.items()):
        if snapshot is not None and time.monotonic() >= deadline:
            raise TimeoutError("Residency snapshot deadline expired")
        path = Path(name).resolve(strict=True)
        if not under_roots(path, roots):
            raise ValueError(f"File is outside the selected roots: {path}")
        if not path.is_file():
            raise ValueError(f"Expected a regular file: {path}")
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as item:
            fd = item.fileno()
            meta = os.fstat(fd)
            size = meta.st_size
            if not stat.S_ISREG(meta.st_mode) or meta.st_uid != os.geteuid() or meta.st_uid != entry["uid"]:
                raise PermissionError(f"Open regular file as its exact owner: {path}")
            if size != entry["size"] or size <= 0:
                raise ValueError(f"Unexpected file size: {path}")
            ranges = entry["ranges"]
            valid_ranges(ranges, size)
            if snapshot is not None and not ranges:
                raise ValueError(f"Snapshot requires at least one selected range: {path}")
            before = list(missing_ranges(current_residency(fd, size), ranges, size))
            if snapshot is not None:
                identity = file_identity(meta)
                if file_identity(os.fstat(fd)) != identity or file_identity(path.stat()) != identity:
                    raise RuntimeError(f"Cache file changed during snapshot: {path}")
                if time.monotonic() >= deadline:
                    raise TimeoutError("Residency snapshot deadline expired")
                snapshot[name] = {"identity": identity, "selected": ranges, "missing": before}
                continue
            missing = sum(length for _, length in before)
            print(json.dumps({"file": name, "selected_pages": sum(b - a for a, b in ranges),
                              "missing_bytes": missing, "reads": len(before)}), flush=True)
            if not warm or not missing:
                continue
            if missing > budget:
                raise RuntimeError(f"Bounded read budget would be exceeded: {path}")
            os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_RANDOM)
            if prefetch:
                warm_pending(fd, before, budget, deadline, wait_for_read, 14 * MIB)
                after_meta = os.fstat(fd)
                if (after_meta.st_size, after_meta.st_mtime_ns) != (size, meta.st_mtime_ns):
                    raise RuntimeError(f"Cache file changed during warming: {path}")
            else:
                for offset, length in before:
                    wait_for_read(deadline)
                    start = time.monotonic()
                    if len(os.pread(fd, length, offset)) != length:
                        raise EOFError(path)
                    time.sleep(max(0, length / (14 * MIB) - (time.monotonic() - start)))
            budget -= missing
            after = sum(length for _, length in missing_ranges(current_residency(fd, size), ranges, size))
            measured = "bytes_hinted" if prefetch else "bytes_read"
            print(json.dumps({"file": name, measured: missing, "missing_after_bytes": after}), flush=True)
            if after:
                raise RuntimeError(f"Warmed ranges did not remain resident: {path}")


def shared_missing(older, newer):
    """Count the bytes absent at both checkpoints, using ordered byte spans."""
    first = second = total = 0
    while first < len(older) and second < len(newer):
        old_offset, old_length = older[first]
        new_offset, new_length = newer[second]
        old_end, new_end = old_offset + old_length, new_offset + new_length
        total += max(0, min(old_end, new_end) - max(old_offset, new_offset))
        if old_end <= new_end:
            first += 1
        if new_end <= old_end:
            second += 1
    return total


def compare_snapshots(before, after):
    for label, expected in (("format", SNAPSHOT_FORMAT), ("page_size", PAGE)):
        if before[label] != expected or after[label] != expected:
            raise ValueError(f"Unsupported cache snapshot {label}")
    if before["boot_id"] != after["boot_id"]:
        raise ValueError("Cache snapshots must come from the same Linux boot")
    if not before["started_ns"] <= before["finished_ns"] <= after["started_ns"] <= after["finished_ns"]:
        raise ValueError("Cache snapshots must be in capture order")
    old_files, new_files = before["files"], after["files"]
    if not old_files or old_files.keys() != new_files.keys():
        raise ValueError("Cache snapshot files differ")

    result = []
    for name, old in old_files.items():
        new = new_files[name]
        if old["identity"] != new["identity"] or old["selected"] != new["selected"]:
            raise ValueError(f"Cache file identity or selection changed: {name}")
        old_missing = sum(length for _, length in old["missing"])
        new_missing = sum(length for _, length in new["missing"])
        common = shared_missing(old["missing"], new["missing"])
        result.append({"file": name, "missing_before_bytes": old_missing, "missing_after_bytes": new_missing,
                       "newly_resident_bytes": old_missing - common, "newly_missing_bytes": new_missing - common})
    return sorted(result, key=lambda row: (-row["newly_resident_bytes"], row["file"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("capture", "inspect", "warm", "snapshot", "compare"))
    parser.add_argument("--root", type=Path, action="append")
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--pid", type=int)
    inputs.add_argument("--manifest", type=Path)
    inputs.add_argument("--full-file", type=Path, action="append")
    inputs.add_argument("--snapshots", type=Path, nargs=2, metavar=("BEFORE", "AFTER"))
    parser.add_argument("--max-mib", type=int, default=1024)
    parser.add_argument("--seconds", type=int, default=180)
    parser.add_argument("--prefetch", action="store_true", help="Use bounded advisory reads when warming")
    args = parser.parse_args()
    if args.prefetch and args.mode != "warm":
        parser.error("--prefetch requires warm")
    if args.mode == "compare":
        if not args.snapshots or args.root:
            parser.error("compare requires --snapshots BEFORE AFTER")
        before, after = (json.loads(path.read_text()) for path in args.snapshots)
        print(json.dumps(compare_snapshots(before, after), indent=2))
        return
    if not args.root or args.snapshots:
        parser.error("Select --root and a PID, manifest or explicit files")
    if args.max_mib <= 0 or args.seconds <= 0 or ((args.mode == "capture") != (args.pid is not None)):
        parser.error("Capture requires a PID. Other file modes require a manifest or explicit files and positive limits.")
    roots = [root.resolve(strict=True) for root in args.root]
    if args.mode == "capture":
        files = capture(args.pid, roots)
        if not files:
            raise RuntimeError("No matching present file-backed pages")
        json.dump({"page_size": PAGE, "files": files}, sys.stdout)
        print()
        return
    if args.manifest:
        data = json.loads(args.manifest.read_text())
        if data["page_size"] != PAGE or not data["files"]:
            raise ValueError("Expected a nonempty page manifest for the current page size")
        files = data["files"]
    else:
        files = {}
        for name in args.full_file:
            path = name.resolve(strict=True)
            meta = path.stat()
            files[str(path)] = {"size": meta.st_size, "uid": meta.st_uid,
                                "ranges": [(0, (meta.st_size + PAGE - 1) // PAGE)]}
    snapshot = None
    if args.mode == "snapshot":
        snapshot = {"format": SNAPSHOT_FORMAT, "page_size": PAGE, "boot_id": BOOT_ID.read_text().strip(),
                    "started_ns": time.monotonic_ns(), "files": {}}
    inspect_files(
        files, roots, args.mode == "warm", args.max_mib * MIB,
        time.monotonic() + args.seconds, prefetch=args.prefetch,
        snapshot=snapshot["files"] if snapshot is not None else None,
    )
    if snapshot is not None:
        snapshot["finished_ns"] = time.monotonic_ns()
        print(json.dumps(snapshot))


if __name__ == "__main__":
    main()

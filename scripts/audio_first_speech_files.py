#!/usr/bin/env python3
"""Select observed Python runtime files and build a bounded cache manifest."""

import argparse
import json
import mmap
import os
import re
import stat
from pathlib import Path

PAGE_SIZE = mmap.PAGESIZE
MAX_TRACE_BYTES = 16 * 1024**2
MAX_FILES = 8192
READ = re.compile(
    rb'\b(?:read|pread64)\(\d+<(?P<path>/[^>\\]+)>, ""(?:\.\.\.)?, '
    rb'\d+(?:, \d+)?\)\s+=\s+(?P<size>\d+)(?:\s|$)'
)


def runtime_path(path, root):
    return path.is_relative_to(root) and (
        path.suffix in (".py", ".pyc") or (path.name == "METADATA" and path.parent.suffix == ".dist-info")
    )


def select(trace, root):
    """Keep successful file reads with elided buffers under the named package root."""
    paths = set()
    total = 0
    while line := trace.readline(MAX_TRACE_BYTES - total + 1):
        total += len(line)
        if total > MAX_TRACE_BYTES:
            raise ValueError("Trace exceeded the input budget")
        match = READ.search(line)
        if not match or int(match["size"]) == 0:
            continue
        path = Path(os.fsdecode(match["path"]))
        if runtime_path(path, root) and ".." not in path.parts:
            paths.add(str(path))
            if len(paths) > MAX_FILES:
                raise ValueError("Trace exceeded the file selection budget")
    if not paths:
        raise ValueError("No matching Python runtime file reads")
    return sorted(paths)


def build_manifest(names, root, max_bytes):
    """Resolve the traced paths against the same candidate image as the file owner."""
    if not isinstance(names, list) or not 0 < len(names) <= MAX_FILES or max_bytes <= 0:
        raise ValueError("Expected a bounded file selection and a positive byte limit")
    root = root.resolve(strict=True)
    total = 0
    files = {}
    for name in names:
        path = Path(name)
        if not path.is_absolute():
            raise ValueError(f"Expected an absolute runtime path: {path}")
        path = path.resolve(strict=True)
        if not runtime_path(path, root):
            raise ValueError(f"Unexpected runtime path: {path}")
        if str(path) in files:
            continue
        meta = path.stat()
        if not stat.S_ISREG(meta.st_mode) or meta.st_uid != os.geteuid() or meta.st_size <= 0:
            raise ValueError(f"Expected a nonempty runtime file owned by the current user: {path}")
        pages = (meta.st_size + PAGE_SIZE - 1) // PAGE_SIZE
        total += pages * PAGE_SIZE
        if total > max_bytes:
            raise ValueError("File selection exceeded the page-rounded manifest budget")
        files[str(path)] = {"size": meta.st_size, "uid": meta.st_uid, "ranges": [[0, pages]]}
    return {"page_size": PAGE_SIZE, "files": files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    selection = sub.add_parser("select", help="Extract file paths from a private strace stream")
    selection.add_argument("trace", type=argparse.FileType("rb"))
    selection.add_argument("--root", type=Path, required=True)
    manifest = sub.add_parser("manifest", help="Build an owner-checked cache manifest")
    manifest.add_argument("selection", type=argparse.FileType("r", encoding="utf-8"))
    manifest.add_argument("--root", type=Path, required=True)
    manifest.add_argument("--max-mib", type=int, required=True)
    args = parser.parse_args()
    if not args.root.is_absolute():
        parser.error("--root must be absolute")
    if args.command == "select":
        result = select(args.trace, args.root)
    else:
        result = build_manifest(json.load(args.selection), args.root, args.max_mib * 1024**2)
    print(json.dumps(result))


if __name__ == "__main__":
    main()

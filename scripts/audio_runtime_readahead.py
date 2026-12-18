"""Linux read-ahead for already selected, pressure-guarded audio cache ranges."""

import ctypes
import mmap
import os
import time

PAGE = mmap.PAGESIZE
HINT_MAX = 64 * 1024
WINDOW_MAX = 1024 * 1024
POLL_SECONDS = 0.025
LIBC = ctypes.CDLL(None, use_errno=True)
LIBC.mincore.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
LIBC.mincore.restype = ctypes.c_int


def range_resident(fd, offset, length):
    with mmap.mmap(fd, length, access=mmap.ACCESS_COPY, offset=offset) as mapped:
        vector = (ctypes.c_ubyte * ((length + PAGE - 1) // PAGE))()
        address = ctypes.addressof(ctypes.c_char.from_buffer(mapped))
        if LIBC.mincore(address, length, vector):
            raise OSError(ctypes.get_errno(), "mincore")
        return all(value & 1 for value in vector)


def pause_before_deadline(deadline, seconds):
    remaining = deadline - time.monotonic()
    if remaining <= 0 or seconds > remaining:
        raise TimeoutError("Warm deadline expired")
    if seconds > 0:
        time.sleep(seconds)


def wait_for_window(fd, window, deadline, wait_for_read):
    while window:
        if time.monotonic() >= deadline:
            raise TimeoutError("Readahead did not become resident within the warm deadline")
        window = [span for span in window if not range_resident(fd, *span)]
        if window:
            wait_for_read(deadline)
            pause_before_deadline(deadline, POLL_SECONDS)


def warm_pending(fd, spans, budget, deadline, wait_for_read, pace):
    """Hint each selected byte once and wait for each bounded window to become resident."""
    size = os.fstat(fd).st_size
    total = 0
    window = []
    window_bytes = 0
    previous_end = 0
    for offset, length in spans:
        end = offset + length
        if (offset % PAGE or offset < previous_end or length <= 0
                or end > size or (end % PAGE and end != size)):
            raise ValueError("Expected ordered page-aligned missing ranges within the file")
        if length > budget - total:
            raise RuntimeError("Bounded read budget would be exceeded")
        previous_end = end
        for start in range(offset, end, HINT_MAX):
            amount = min(HINT_MAX, end - start)
            if window_bytes + amount > WINDOW_MAX:
                wait_for_window(fd, window, deadline, wait_for_read)
                window.clear()
                window_bytes = 0
            wait_for_read(deadline)
            started = time.monotonic()
            if started + amount / pace >= deadline:
                raise TimeoutError("Warm deadline expired before paced readahead")
            os.posix_fadvise(fd, start, amount, os.POSIX_FADV_WILLNEED)
            window.append((start, amount))
            window_bytes += amount
            total += amount
            pause_before_deadline(deadline, max(0, amount / pace - (time.monotonic() - started)))
    wait_for_window(fd, window, deadline, wait_for_read)

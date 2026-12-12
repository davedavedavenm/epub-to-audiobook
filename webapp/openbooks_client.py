import logging
import os
from pathlib import Path
import re
import threading
import time

import requests
from outbound_tls import reject_protected_redirect, request_kwargs

logger = logging.getLogger(__name__)

BOOK_FINDER_URL = os.getenv("BOOK_FINDER_URL", "http://192.168.1.113:8095").rstrip("/")
ALLOWED_EXTS = {".epub", ".azw3", ".mobi", ".pdf"}
# The upstream service allows 180 seconds for a download and 25 for ingestion.
GRAB_TIMEOUT = 215.0


def _safe_upload_dest(upload_dir, raw_filename: str) -> Path:
    root = Path(upload_dir).resolve()
    root.mkdir(parents=True, exist_ok=True)
    base = Path(str(raw_filename or "").replace("\x00", "")).name
    base = re.sub(r"[^A-Za-z0-9._ \-()\[\]]+", "_", base).strip(" .")
    if not base or base in {".", ".."}:
        base = "book.epub"
    suffix = Path(base).suffix.lower()
    if suffix not in ALLOWED_EXTS:
        stem = Path(base).stem or "book"
        base = f"{stem}.epub"
    dest = (root / base).resolve()
    if not dest.is_relative_to(root) or dest == root:
        raise ValueError(f"Unsafe upload filename: {raw_filename!r}")
    return dest


def search_books(query: str, timeout: float = 95.0):
    """Proxy Book Finder search over LAN HTTP to docker-vm's unified cwa-book-bot service."""
    clean_query = (query or "").strip()
    if not clean_query:
        return []
    resp = requests.get(
        f"{BOOK_FINDER_URL}/api/bookfinder/search",
        params={"q": clean_query},
        timeout=timeout,
        **request_kwargs("BOOK_FINDER", f"{BOOK_FINDER_URL}/api/bookfinder/search"),
    )
    reject_protected_redirect(resp, "BOOK_FINDER")
    resp.raise_for_status()
    data = resp.json()
    return data.get("results") or []


def _bg_sync_to_uploads(
    book_id=None,
    filename=None,
    upload_dir=None,
    wait_s: float = 90.0,
    poll_s: float = 4.0,
) -> bool:
    """Pull a grabbed book from docker-vm:8095/api/bookfinder/file into local UPLOAD_DIR."""
    target_dir = upload_dir or os.getenv("UPLOAD_DIR", "/data/uploads")
    fallback_name = filename or (f"calibre_{book_id}.epub" if book_id is not None else "book.epub")
    dest = _safe_upload_dest(target_dir, fallback_name)
    if dest.exists() and dest.stat().st_size > 0:
        return True

    params = {"book_id": int(book_id)} if book_id is not None else {"filename": Path(str(filename)).name}
    deadline = time.monotonic() + max(0.0, float(wait_s))
    while True:
        try:
            resp = requests.get(
                f"{BOOK_FINDER_URL}/api/bookfinder/file",
                params=params,
                stream=True,
                timeout=60,
                **request_kwargs("BOOK_FINDER", f"{BOOK_FINDER_URL}/api/bookfinder/file"),
            )
            reject_protected_redirect(resp, "BOOK_FINDER")
            if resp.status_code == 200:
                tmp = dest.with_name(f".{dest.name}.tmp")
                with tmp.open("wb") as out:
                    for chunk in resp.iter_content(chunk_size=65536):
                        if chunk:
                            out.write(chunk)
                if tmp.stat().st_size > 0:
                    tmp.replace(dest)
                    logger.info("Synced grabbed book to %s", dest)
                    return True
                tmp.unlink(missing_ok=True)
        except Exception as exc:
            logger.warning("Background fetch for %s failed: %s", fallback_name, exc)
        if time.monotonic() >= deadline:
            break
        time.sleep(poll_s)
    logger.warning("Could not fetch %s from %s into %s", fallback_name, BOOK_FINDER_URL, target_dir)
    return False


def request_book_grab(command: str, title: str = "", author: str = "", timeout: float = GRAB_TIMEOUT):
    """Request the Calibre import and wait for Book Finder's result."""
    clean_cmd = (command or "").strip()
    if not clean_cmd:
        raise ValueError("No download command specified")

    resp = requests.post(
        f"{BOOK_FINDER_URL}/api/bookfinder/grab",
        json={"command": clean_cmd, "title": title, "author": author},
        timeout=timeout,
        **request_kwargs("BOOK_FINDER", f"{BOOK_FINDER_URL}/api/bookfinder/grab"),
    )
    reject_protected_redirect(resp, "BOOK_FINDER")
    resp.raise_for_status()
    data = resp.json()
    if data.get("status") != "success":
        raise RuntimeError(data.get("error") or data.get("message") or "Book Finder grab failed")
    return data


def grab_and_import_book(command: str, title: str = "", author: str = "", timeout: float = GRAB_TIMEOUT):
    """Trigger a Calibre import and fetch a studio upload copy."""
    data = request_book_grab(command, title, author, timeout)
    filename = data.get("filename") or ""
    calibre_id = data.get("calibre_id")
    if calibre_id is not None or filename:
        sync_thread = threading.Thread(
            target=_bg_sync_to_uploads,
            kwargs={"book_id": calibre_id, "filename": filename or f"{title or 'book'}.epub"},
            daemon=True,
        )
        sync_thread.start()

    return {
        "status": "success",
        "filename": filename or title,
        "title": data.get("title") or title or filename,
        "author": data.get("author") or author or "Unknown",
        "calibre_id": calibre_id,
        "ingested": bool(data.get("ingested")),
        "library_url": data.get("library_url"),
        "message": data.get("message") or f"Successfully grabbed '{filename or title}' into Calibre.",
    }

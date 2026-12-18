#!/usr/bin/env python3
"""Check the Book Finder bind boundary in resolved Compose JSON."""

import json
from pathlib import PurePosixPath
from posixpath import normpath
import sys
from urllib.parse import urlsplit

IDENTITY_DIR = PurePosixPath("/run/bookfinder-tls")


def path(value):
    return PurePosixPath(normpath(value.replace("\\", "/")))


def validate(config):
    services = config["services"]
    web = services["webapp"]
    environment = web["environment"]
    endpoint = urlsplit(environment["BOOK_FINDER_URL"])
    if endpoint.scheme != "https" or not endpoint.hostname or endpoint.username is not None:
        raise ValueError("Book Finder opt-in requires an HTTPS origin")
    for name in ("BOOK_FINDER_TLS_REQUIRED", "BOOK_FINDER_MTLS_REQUIRED"):
        if environment.get(name) != "1":
            raise ValueError(f"Book Finder opt-in must set {name}=1")
    for name, filename in (("CA_BUNDLE", "ca.pem"), ("CLIENT_CERT", "client.pem"), ("CLIENT_KEY", "client.key")):
        if environment.get(f"BOOK_FINDER_TLS_{name}") != str(IDENTITY_DIR / filename):
            raise ValueError(f"Book Finder {name} must be inside its dedicated mount")

    mounts = [mount for mount in web.get("volumes", []) if path(mount["target"]) == IDENTITY_DIR]
    if (len(mounts) != 1 or mounts[0]["type"] != "bind" or mounts[0].get("read_only") is not True
            or mounts[0].get("bind", {}).get("create_host_path") is not False):
        raise ValueError("The webapp requires one read-only Book Finder bind to an existing directory")
    source = path(mounts[0]["source"])
    if source.parts[-2:] != (".secrets", "bookfinder-tls"):
        raise ValueError("Book Finder must use its dedicated host directory")

    for name, service in services.items():
        if name == "webapp":
            continue
        if any(key.startswith("BOOK_FINDER_") for key in service.get("environment", {})):
            raise ValueError(f"{name} receives Book Finder settings")
        for mount in service.get("volumes", []):
            if mount["type"] == "bind":
                mounted = path(mount["source"])
                if source.is_relative_to(mounted) or mounted.is_relative_to(source):
                    raise ValueError(f"{name} has a host bind overlapping the Book Finder identity directory")


if __name__ == "__main__":
    try:
        validate(json.load(sys.stdin))
    except (KeyError, TypeError, ValueError) as exc:
        sys.exit(f"Book Finder Compose bind check failed: {exc}")
    print("Book Finder direct bind checks passed")

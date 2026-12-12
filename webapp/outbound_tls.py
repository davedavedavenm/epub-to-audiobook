"""Opt-in, fail-closed TLS settings for service-owned outbound HTTP clients.

Protected services select ``<SERVICE>_TLS_REQUIRED=1`` and provide a CA bundle.
An optional client certificate and key enable mutual TLS. The default path
continues to use Requests' normal trust store for HTTPS and existing HTTP LAN
routes until a service has an identity provisioned.
"""

import os
from pathlib import Path
from urllib.parse import urlsplit


class ProtectedTLSConfigurationError(ValueError):
    """The caller selected protected TLS without a complete safe config."""


def protected_mode_enabled(service: str) -> bool:
    """Whether any protected-mode switch or trust identity was configured."""
    prefix = service.upper()
    flag = os.getenv(f"{prefix}_TLS_REQUIRED", "0").strip().lower()
    if flag in {"1", "true", "yes", "on"}:
        required = True
    elif flag in {"", "0", "false", "no", "off"}:
        required = False
    else:
        raise ProtectedTLSConfigurationError(
            f"{prefix}_TLS_REQUIRED must be a boolean value"
        )
    configured = any(os.getenv(f"{prefix}_TLS_{field}", "").strip()
                     for field in ("CA_BUNDLE", "CLIENT_CERT", "CLIENT_KEY"))
    return required or configured


def request_kwargs(service: str, url: str) -> dict:
    """Return Requests TLS options, refusing plaintext or implicit trust in
    protected mode. ``service`` is a stable environment prefix, e.g.
    ``OLLAMA``, ``BOOK_FINDER`` or ``TTS``.
    """
    prefix = service.upper()
    ca_bundle = os.getenv(f"{prefix}_TLS_CA_BUNDLE", "").strip()
    client_cert = os.getenv(f"{prefix}_TLS_CLIENT_CERT", "").strip()
    client_key = os.getenv(f"{prefix}_TLS_CLIENT_KEY", "").strip()

    # Setting a trust bundle or identity is an explicit protected-mode choice
    # even if the boolean was accidentally omitted. Never downgrade it.
    if not protected_mode_enabled(prefix):
        return {}

    if urlsplit(url).scheme.lower() != "https":
        raise ProtectedTLSConfigurationError(
            f"{prefix} protected TLS requires an https:// endpoint"
        )
    if not ca_bundle:
        raise ProtectedTLSConfigurationError(
            f"{prefix}_TLS_CA_BUNDLE is required when protected TLS is enabled"
        )
    if not Path(ca_bundle).is_file() or not os.access(ca_bundle, os.R_OK):
        raise ProtectedTLSConfigurationError(
            f"{prefix}_TLS_CA_BUNDLE must name a readable CA bundle file"
        )
    if bool(client_cert) != bool(client_key):
        raise ProtectedTLSConfigurationError(
            f"{prefix} TLS client certificate and key must be configured together"
        )

    # Do not let Requests follow a protected endpoint's redirect to a different
    # host or plaintext URL. The caller must treat any 3xx as an error too.
    result = {"verify": ca_bundle, "allow_redirects": False}
    if client_cert:
        if (not Path(client_cert).is_file() or not Path(client_key).is_file()
                or not os.access(client_cert, os.R_OK) or not os.access(client_key, os.R_OK)):
            raise ProtectedTLSConfigurationError(
                f"{prefix} TLS client certificate and key must be readable files"
            )
        result["cert"] = (client_cert, client_key)
    return result


def reject_protected_redirect(response, service: str) -> None:
    """Raise for redirects in protected mode, even though 3xx is not an HTTP
    error to ``Response.raise_for_status``.
    """
    prefix = service.upper()
    if protected_mode_enabled(prefix) and 300 <= response.status_code < 400:
        response.close()
        raise ProtectedTLSConfigurationError(
            f"{prefix} protected TLS endpoint returned a redirect"
        )

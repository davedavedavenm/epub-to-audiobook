"""Synthetic, local-only tests for protected outbound service TLS."""

import http.server
import json
import ast
import os
from pathlib import Path
import socket
import ssl
import shutil
import sys
import subprocess
import threading
from unittest.mock import Mock
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qs, urlsplit

import pytest
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "webapp"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from outbound_tls import (  # noqa: E402
    ProtectedTLSConfigurationError,
    reject_protected_redirect,
    request_kwargs,
)
import convert_book  # noqa: E402


def _make_test_certificates(directory: Path, *, for_client=False):
    name = "synthetic-epub-client" if for_client else "localhost"
    purpose = "clientAuth" if for_client else "serverAuth"
    try:
        from cryptography import x509
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID
    except ImportError:
        openssl = shutil.which("openssl")
        if not openssl:
            pytest.skip("cryptography or OpenSSL CLI is required for synthetic certificates")
        ca_path = directory / "test-ca.pem"
        ca_key = directory / "test-ca.key"
        server_path = directory / "server.pem"
        server_key = directory / "server.key"
        csr = directory / "server.csr"
        extensions = directory / "server.ext"
        extensions.write_text(
            f"subjectAltName=DNS:{name}\n"
            "subjectKeyIdentifier=hash\n"
            "authorityKeyIdentifier=keyid,issuer\n"
            "keyUsage=digitalSignature,keyEncipherment\n"
            f"extendedKeyUsage={purpose}\n",
            encoding="ascii",
        )
        commands = [
            [openssl, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", str(ca_key),
             "-out", str(ca_path), "-subj", "/CN=synthetic-test-ca", "-days", "1",
             "-addext", "basicConstraints=critical,CA:TRUE",
             "-addext", "keyUsage=critical,keyCertSign,cRLSign",
             "-addext", "subjectKeyIdentifier=hash"],
            [openssl, "req", "-newkey", "rsa:2048", "-nodes", "-keyout", str(server_key),
             "-out", str(csr), "-subj", f"/CN={name}"],
            [openssl, "x509", "-req", "-in", str(csr), "-CA", str(ca_path), "-CAkey", str(ca_key),
             "-CAcreateserial", "-out", str(server_path), "-days", "1", "-extfile", str(extensions)],
        ]
        for command in commands:
            subprocess.run(command, check=True, capture_output=True, text=True)
        return ca_path, server_path, server_key

    ca_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    ca_name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "synthetic-test-ca")])
    now = datetime.now(timezone.utc)
    ca_cert = (
        x509.CertificateBuilder()
        .subject_name(ca_name)
        .issuer_name(ca_name)
        .public_key(ca_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=1))
        .not_valid_after(now + timedelta(days=1))
        .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(ca_key.public_key()), critical=False)
        .add_extension(x509.KeyUsage(
            digital_signature=False, content_commitment=False, key_encipherment=False,
            data_encipherment=False, key_agreement=False, key_cert_sign=True,
            crl_sign=True, encipher_only=None, decipher_only=None,
        ), critical=True)
        .sign(ca_key, hashes.SHA256())
    )
    server_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    server_cert = (
        x509.CertificateBuilder()
        .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)]))
        .issuer_name(ca_name)
        .public_key(server_key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=1))
        .not_valid_after(now + timedelta(days=1))
        .add_extension(x509.SubjectAlternativeName([x509.DNSName(name)]), critical=False)
        .add_extension(x509.AuthorityKeyIdentifier.from_issuer_subject_key_identifier(
            x509.SubjectKeyIdentifier.from_public_key(ca_key.public_key())), critical=False)
        .add_extension(x509.ExtendedKeyUsage([
            ExtendedKeyUsageOID.CLIENT_AUTH if for_client else ExtendedKeyUsageOID.SERVER_AUTH
        ]), critical=False)
        .sign(ca_key, hashes.SHA256())
    )
    ca_path = directory / "test-ca.pem"
    server_path = directory / "server.pem"
    key_path = directory / "server.key"
    ca_path.write_bytes(ca_cert.public_bytes(serialization.Encoding.PEM))
    server_path.write_bytes(server_cert.public_bytes(serialization.Encoding.PEM))
    key_path.write_bytes(server_key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ))
    return ca_path, server_path, key_path


class _Handler(http.server.BaseHTTPRequestHandler):
    calls = 0

    def do_GET(self):
        type(self).calls += 1
        if self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "http://127.0.0.1:1/downgrade")
            self.end_headers()
            return
        payload = b"synthetic-ok"
        self.send_response(200)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_POST(self):
        type(self).calls += 1
        self.rfile.read(int(self.headers.get("Content-Length", "0")))
        payload = json.dumps({"choices": [{"message": {"content": "synthetic-ok"}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *_args):
        pass


@pytest.fixture
def local_tls_origin(tmp_path):
    ca_cert, server_cert, server_key = _make_test_certificates(tmp_path)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(server_cert, server_key)
    server.socket = context.wrap_socket(server.socket, server_side=True)
    _Handler.calls = 0
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"https://localhost:{server.server_port}", ca_cert
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)


def _set_protected_mode(monkeypatch, ca_bundle):
    monkeypatch.setenv("BOOK_FINDER_TLS_REQUIRED", "1")
    monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", str(ca_bundle))


class _BookFinderMTLSHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path)
        query = parse_qs(path.query).get("q", [""])[0]
        peer = dict(item[0] for item in self.connection.getpeercert()["subject"])
        self.server.seen.append((path.path, peer["commonName"], self.connection.version()))
        if query == "redirect":
            self.send_response(302)
            self.send_header("Location", self.server.redirect_target)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'{"results":[{"title":"synthetic"}]}')

    def log_message(self, *_args):
        pass


@pytest.fixture
def book_finder_mtls_origin(tmp_path):
    certificates = []
    for name in ("server", "client", "untrusted"):
        directory = tmp_path / name
        directory.mkdir()
        certificates.append(_make_test_certificates(directory, for_client=name != "server"))
    server_ca, server_cert, server_key = certificates[0]
    client_ca, client_cert, client_key = certificates[1]
    _, wrong_cert, wrong_key = certificates[2]
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(server_cert, server_key)
    context.load_verify_locations(cafile=str(client_ca))
    context.verify_mode = ssl.CERT_REQUIRED

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _BookFinderMTLSHandler)
    with server, http.server.ThreadingHTTPServer(("127.0.0.1", 0), _BookFinderMTLSHandler) as trap:
        server.socket = context.wrap_socket(server.socket, server_side=True)
        trap.socket = context.wrap_socket(trap.socket, server_side=True)
        server.seen, trap.seen = [], []
        server.redirect_target = f"https://localhost:{trap.server_port}/trap"
        threads = [threading.Thread(target=s.serve_forever, daemon=True) for s in (server, trap)]
        for thread in threads:
            thread.start()
        try:
            yield server, trap, server_ca, client_cert, client_key, wrong_cert, wrong_key
        finally:
            server.shutdown()
            trap.shutdown()
            for thread in threads:
                thread.join(timeout=3)


def test_book_finder_mtls(book_finder_mtls_origin, monkeypatch):
    import openbooks_client

    server, trap, server_ca, cert, key, wrong_cert, wrong_key = book_finder_mtls_origin
    url = f"https://localhost:{server.server_port}"
    monkeypatch.setattr(openbooks_client, "BOOK_FINDER_URL", url)
    monkeypatch.setenv("BOOK_FINDER_TLS_REQUIRED", "0")
    monkeypatch.setenv("BOOK_FINDER_MTLS_REQUIRED", "1")
    for name in ("CA_BUNDLE", "CLIENT_CERT", "CLIENT_KEY"):
        monkeypatch.delenv(f"BOOK_FINDER_TLS_{name}", raising=False)
    with pytest.raises(ProtectedTLSConfigurationError, match="requires an https"):
        request_kwargs("BOOK_FINDER", url.replace("https:", "http:"))
    with pytest.raises(ProtectedTLSConfigurationError, match="CA_BUNDLE is required"):
        openbooks_client.search_books("missing-trust", timeout=2)

    monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", str(server_ca))
    with pytest.raises(ProtectedTLSConfigurationError, match="requires a client certificate and key"):
        openbooks_client.search_books("missing-identity", timeout=2)
    with monkeypatch.context() as optional_identity:
        optional_identity.setenv("BOOK_FINDER_MTLS_REQUIRED", "0")
        # A rejected client certificate can surface as a TLS alert or a
        # connection reset, depending on OpenSSL and the HTTP client's version.
        with pytest.raises(requests.exceptions.ConnectionError):
            openbooks_client.search_books("certificate-required-by-server", timeout=2)
    monkeypatch.setenv("BOOK_FINDER_TLS_CLIENT_CERT", str(cert))
    with pytest.raises(ProtectedTLSConfigurationError, match="configured together"):
        openbooks_client.search_books("half-pair", timeout=2)
    monkeypatch.setenv("BOOK_FINDER_TLS_CLIENT_KEY", str(wrong_key))
    with pytest.raises(requests.exceptions.SSLError):
        openbooks_client.search_books("mismatched-key", timeout=2)
    monkeypatch.setenv("BOOK_FINDER_TLS_CLIENT_CERT", str(wrong_cert))
    with pytest.raises(requests.exceptions.ConnectionError):
        openbooks_client.search_books("untrusted-client", timeout=2)
    monkeypatch.setenv("BOOK_FINDER_TLS_CLIENT_CERT", str(cert))
    monkeypatch.setenv("BOOK_FINDER_TLS_CLIENT_KEY", str(key))
    monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", requests.certs.where())
    with pytest.raises(requests.exceptions.SSLError):
        openbooks_client.search_books("untrusted-server", timeout=2)
    monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", str(server_ca))
    assert not any("cert" in request_kwargs(service, url) for service in (
        "BOOK_DOWNLOAD", "OLLAMA", "LLM", "TTS"
    ))
    assert openbooks_client.search_books("trusted", timeout=2) == [{"title": "synthetic"}]
    with pytest.raises(ProtectedTLSConfigurationError, match="returned a redirect"):
        openbooks_client.search_books("redirect", timeout=2)
    assert [(path, peer) for path, peer, _ in server.seen] == [
        ("/api/bookfinder/search", "synthetic-epub-client"),
        ("/api/bookfinder/search", "synthetic-epub-client"),
    ]
    assert trap.seen == []


def test_protected_tls_accepts_test_identity_and_legacy_mode_rolls_back(local_tls_origin, monkeypatch):
    base, ca_bundle = local_tls_origin
    monkeypatch.delenv("BOOK_FINDER_TLS_REQUIRED", raising=False)
    monkeypatch.delenv("BOOK_FINDER_TLS_CA_BUNDLE", raising=False)
    assert request_kwargs("BOOK_FINDER", base) == {}

    _set_protected_mode(monkeypatch, ca_bundle)
    options = request_kwargs("BOOK_FINDER", base)
    response = requests.get(f"{base}/ok", timeout=3, **options)
    reject_protected_redirect(response, "BOOK_FINDER")
    response.raise_for_status()
    assert response.content == b"synthetic-ok"
    assert options["verify"] == str(ca_bundle)
    assert options["allow_redirects"] is False


def test_protected_tls_rejects_wrong_server_identity(local_tls_origin, monkeypatch):
    base, ca_bundle = local_tls_origin
    _set_protected_mode(monkeypatch, ca_bundle)
    wrong_identity_url = base.replace("localhost", "127.0.0.1")
    with pytest.raises(requests.exceptions.SSLError):
        requests.get(wrong_identity_url, timeout=3,
                     **request_kwargs("BOOK_FINDER", wrong_identity_url))
    assert _Handler.calls == 0


def test_protected_tls_fails_closed_on_connection_and_redirect(local_tls_origin, monkeypatch):
    base, ca_bundle = local_tls_origin
    _set_protected_mode(monkeypatch, ca_bundle)

    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        refused_port = probe.getsockname()[1]
    refused_url = f"https://localhost:{refused_port}/unavailable"
    with pytest.raises(requests.exceptions.ConnectionError):
        requests.get(refused_url, timeout=1,
                     **request_kwargs("BOOK_FINDER", refused_url))

    response = requests.get(f"{base}/redirect", timeout=3,
                            **request_kwargs("BOOK_FINDER", base))
    with pytest.raises(ProtectedTLSConfigurationError, match="returned a redirect"):
        reject_protected_redirect(response, "BOOK_FINDER")
    assert _Handler.calls == 1


@pytest.mark.parametrize("url,ca,extra_env", [
    ("http://service.local", "present", {}),
    ("https://service.local", "", {}),
    ("https://service.local", "missing", {}),
    ("https://service.local", "present", {"BOOK_FINDER_TLS_CLIENT_CERT": "cert.pem"}),
])
def test_protected_tls_rejects_incomplete_or_plaintext_config(
    tmp_path, monkeypatch, url, ca, extra_env
):
    monkeypatch.setenv("BOOK_FINDER_TLS_REQUIRED", "1")
    monkeypatch.delenv("BOOK_FINDER_TLS_CA_BUNDLE", raising=False)
    monkeypatch.delenv("BOOK_FINDER_TLS_CLIENT_CERT", raising=False)
    monkeypatch.delenv("BOOK_FINDER_TLS_CLIENT_KEY", raising=False)
    if ca == "present":
        ca = tmp_path / "ca.pem"
        ca.write_text("synthetic", encoding="ascii")
        monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", str(ca))
    elif ca == "missing":
        monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", str(tmp_path / "absent.pem"))
    for name, value in extra_env.items():
        monkeypatch.setenv(name, value)

    with pytest.raises(ProtectedTLSConfigurationError):
        request_kwargs("BOOK_FINDER", url)


def test_malformed_protected_mode_flag_fails_closed(monkeypatch):
    monkeypatch.setenv("BOOK_FINDER_TLS_REQUIRED", "enabled-ish")
    with pytest.raises(ProtectedTLSConfigurationError, match="must be a boolean"):
        request_kwargs("BOOK_FINDER", "http://books.test")


def test_book_finder_and_book_tts_clients_pass_explicit_trust(tmp_path, monkeypatch):
    import openbooks_client

    ca_bundle = tmp_path / "trusted-ca.pem"
    ca_bundle.write_text("synthetic CA placeholder", encoding="ascii")
    monkeypatch.setenv("BOOK_FINDER_TLS_REQUIRED", "1")
    monkeypatch.setenv("BOOK_FINDER_TLS_CA_BUNDLE", str(ca_bundle))
    monkeypatch.setattr(openbooks_client, "BOOK_FINDER_URL", "https://books.test")
    finder_response = Mock(status_code=200)
    finder_response.json.return_value = {"results": []}
    finder_calls = []

    def fake_get(url, **kwargs):
        finder_calls.append((url, kwargs))
        return finder_response

    monkeypatch.setattr(openbooks_client.requests, "get", fake_get)
    assert openbooks_client.search_books("Synthetic") == []
    assert finder_calls[0][1]["verify"] == str(ca_bundle)
    assert finder_calls[0][1]["allow_redirects"] is False

    monkeypatch.setenv("TTS_TLS_REQUIRED", "1")
    monkeypatch.setenv("TTS_TLS_CA_BUNDLE", str(ca_bundle))
    tts_response = Mock(status_code=200)
    tts_calls = []

    def fake_post(url, **kwargs):
        tts_calls.append((url, kwargs))
        return tts_response

    monkeypatch.setattr(convert_book.requests, "post", fake_post)
    assert convert_book._post_speech(
        "https://tts.test/v1/audio/speech", {"voice": "synthetic"}, 1
    ) is tts_response
    assert tts_calls[0][1]["verify"] == str(ca_bundle)
    assert tts_calls[0][1]["allow_redirects"] is False


def test_direct_book_url_download_uses_local_explicitly_trusted_origin(
    local_tls_origin, tmp_path, monkeypatch
):
    base, ca_bundle = local_tls_origin
    monkeypatch.setenv("BOOK_DOWNLOAD_TLS_REQUIRED", "1")
    monkeypatch.setenv("BOOK_DOWNLOAD_TLS_CA_BUNDLE", str(ca_bundle))
    destination = tmp_path / "synthetic.epub"
    convert_book._download_epub_url(f"{base}/book.epub", destination)
    assert destination.read_bytes() == b"synthetic-ok"


def test_native_ollama_v1_client_authenticates_tls_identity(local_tls_origin, monkeypatch):
    base, ca_bundle = local_tls_origin
    source = (Path(__file__).resolve().parents[1] / "webapp" / "app.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    ollama_function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "_ollama_chat"
    )
    module = ast.Module(body=[ollama_function], type_ignores=[])
    isolated = {
        "os": os,
        "requests": requests,
        "get_setting": lambda _key: None,
        "outbound_tls_kwargs": request_kwargs,
        "reject_protected_redirect": reject_protected_redirect,
    }
    exec(compile(module, "webapp/app.py", "exec"), isolated)
    ollama_chat = isolated["_ollama_chat"]
    monkeypatch.setenv("OLLAMA_URL", f"{base}/v1")
    monkeypatch.setenv("OLLAMA_MODEL", "synthetic-model")
    monkeypatch.setenv("OLLAMA_TLS_REQUIRED", "1")
    monkeypatch.setenv("OLLAMA_TLS_CA_BUNDLE", str(ca_bundle))
    assert ollama_chat([{"role": "user", "content": "synthetic prompt"}]) == "synthetic-ok"
    assert _Handler.calls == 1

    wrong_identity_url = base.replace("localhost", "127.0.0.1") + "/v1"
    monkeypatch.setenv("OLLAMA_URL", wrong_identity_url)
    with pytest.raises(requests.exceptions.SSLError):
        ollama_chat([{"role": "user", "content": "synthetic prompt"}])
    assert _Handler.calls == 1

"""Health endpoint smoke tests for the standalone TTS services."""

import importlib.util
import httpx
import urllib.request
from pathlib import Path

from fastapi.testclient import TestClient


ROOT = Path(__file__).resolve().parents[1]


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _deny_network(monkeypatch):
    def blocked(*_args, **_kwargs):
        raise AssertionError("health check attempted an outbound HTTP request")

    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", blocked)
    monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", blocked)
    monkeypatch.setattr(urllib.request, "urlopen", blocked)


def test_gemini_health_is_unconfigured_without_credentials_or_network(
    tmp_path, monkeypatch
):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_FREE_PROJECT_ID", raising=False)
    monkeypatch.delenv("GEMINI_FREE_PROJECT_CONFIRMED", raising=False)
    monkeypatch.setenv("GEMINI_USAGE_DIR", str(tmp_path / "usage"))
    _deny_network(monkeypatch)
    gemini = _load_module("health_test_gemini_server", ROOT / "gemini" / "server.py")

    client = TestClient(gemini.app)
    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["status"] == "unconfigured"
    assert response.json()["configured"] is False
    assert response.json()["project_id"] is None
    assert response.json()["free_project_confirmed"] is False

    monkeypatch.setenv("GEMINI_API_KEY", "test-only-placeholder")
    monkeypatch.setenv("GEMINI_FREE_PROJECT_ID", "test-only-project")
    monkeypatch.setenv("GEMINI_FREE_PROJECT_CONFIRMED", "1")
    configured_response = client.get("/health")

    assert configured_response.status_code == 200
    assert configured_response.json()["status"] == "ok"
    assert configured_response.json()["configured"] is True
    assert configured_response.json()["project_id"] == "test-only-project"
    assert configured_response.json()["free_project_confirmed"] is True


def test_tts_proxy_health_is_local_and_does_not_require_provider(
    tmp_path, monkeypatch
):
    monkeypatch.setenv("TRANSCRIPTS_DIR", str(tmp_path / "transcripts"))
    monkeypatch.setenv("DB_PATH", str(tmp_path / "jobs.db"))
    monkeypatch.delenv("AWS_ACCESS_KEY_ID", raising=False)
    monkeypatch.delenv("AWS_SECRET_ACCESS_KEY", raising=False)
    monkeypatch.delenv("DEEPGRAM_API_KEY", raising=False)
    monkeypatch.delenv("INWORLD_API_KEY", raising=False)
    _deny_network(monkeypatch)
    proxy = _load_module("health_test_tts_proxy", ROOT / "tts_proxy" / "proxy.py")

    response = TestClient(proxy.app).get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"ok": True}

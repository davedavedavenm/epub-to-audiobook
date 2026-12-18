import pytest

from scripts.check_book_finder_compose import validate


@pytest.fixture
def config():
    return {"services": {
        "webapp": {
            "environment": {
                "BOOK_FINDER_URL": "https://bookfinder.example.test:8496",
                "BOOK_FINDER_TLS_REQUIRED": "1",
                "BOOK_FINDER_MTLS_REQUIRED": "1",
                "BOOK_FINDER_TLS_CA_BUNDLE": "/run/bookfinder-tls/ca.pem",
                "BOOK_FINDER_TLS_CLIENT_CERT": "/run/bookfinder-tls/client.pem",
                "BOOK_FINDER_TLS_CLIENT_KEY": "/run/bookfinder-tls/client.key",
            },
            "volumes": [{"source": "/srv/epub/.secrets/bookfinder-tls", "target": "/run/bookfinder-tls",
                         "type": "bind", "read_only": True, "bind": {"create_host_path": False}}],
        },
        "worker": {
            "environment": {"DOCKER_HOST": "tcp://docker-socket-proxy:2375"},
            "volumes": [{"source": "/srv/epub/data", "target": "/data", "type": "bind"}],
        },
    }}


def test_accepts_dedicated_webapp_mount(config):
    validate(config)


@pytest.mark.parametrize("source", ("/srv/epub", "/srv/epub/.secrets/bookfinder-tls",
                                    "/srv/epub/.secrets/bookfinder-tls/client.key"))
def test_rejects_worker_binds_that_overlap_identity_source(config, source):
    config["services"]["worker"]["volumes"].append({"source": source, "target": "/worker-files", "type": "bind"})
    with pytest.raises(ValueError, match="worker has a host bind overlapping"):
        validate(config)


def test_rejects_accidental_worker_settings(config):
    config["services"]["worker"]["environment"]["BOOK_FINDER_TLS_CLIENT_KEY"] = "/worker-files/client.key"
    with pytest.raises(ValueError, match="worker receives Book Finder settings"):
        validate(config)


def test_requires_both_tls_flags_and_existing_mount(config):
    web = config["services"]["webapp"]
    web["environment"]["BOOK_FINDER_TLS_REQUIRED"] = "0"
    with pytest.raises(ValueError, match="must set BOOK_FINDER_TLS_REQUIRED=1"):
        validate(config)
    web["environment"]["BOOK_FINDER_TLS_REQUIRED"] = "1"
    web["volumes"][0]["bind"]["create_host_path"] = True
    with pytest.raises(ValueError, match="existing directory"):
        validate(config)

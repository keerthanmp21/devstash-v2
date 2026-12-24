from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config import Settings, get_settings
from app.main import app


@pytest.fixture
def client() -> Iterator[TestClient]:
    # yield + clear: every test starts with no overrides, whatever the previous test did.
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_healthz_returns_ok(client: TestClient) -> None:
    response = client.get("/api/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "environment": "test"}


def test_healthz_reports_configured_environment(client: TestClient) -> None:
    app.dependency_overrides[get_settings] = lambda: Settings(environment="production")

    response = client.get("/api/healthz")

    assert response.json()["environment"] == "production"


def test_healthz_is_only_served_under_api_prefix(client: TestClient) -> None:
    # The proxy forwards /api/* unchanged; a route outside the prefix would be unreachable
    # from the browser.
    assert client.get("/healthz").status_code == 404


def test_settings_reject_unknown_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "prod")

    with pytest.raises(ValidationError):
        Settings()


def test_app_refuses_to_start_with_invalid_settings(monkeypatch: pytest.MonkeyPatch) -> None:
    # monkeypatch.setenv undoes itself after the test, so ENVIRONMENT=test is back for the rest.
    monkeypatch.setenv("ENVIRONMENT", "prod")
    # get_settings is cached: an earlier test may already hold a valid Settings, which would
    # let startup "succeed" without ever reading ENVIRONMENT=prod.
    get_settings.cache_clear()
    try:
        with pytest.raises(ValidationError):
            # Only `with` runs the app's startup (lifespan); a bare TestClient(app) skips it
            # and would hide the bug until the first request.
            with TestClient(app):
                pass
    finally:
        # finally: even if this test fails, later tests must not inherit a cache built here.
        get_settings.cache_clear()

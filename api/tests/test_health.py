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


def test_invalid_environment_fails_at_startup(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "prod")

    with pytest.raises(ValidationError):
        Settings()

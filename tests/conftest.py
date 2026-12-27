import pytest
from fastapi.testclient import TestClient
from app.main import create_app  # ✅ FIXED: create_app exists now


@pytest.fixture
def app():
    """Create app"""
    return create_app()


@pytest.fixture
def client(app):
    """Test client"""
    return TestClient(app)


@pytest.fixture
def mock_session():
    """Mock session data"""
    from app.models.session import SessionData
    return SessionData(
        user_id="test-user-id",
        email="test@example.com",
        name="Test User",
        username="testuser",
        provider="keycloak",
        access_token="mock-token",
        roles=["app-user"],
        groups=["/users"],
    )

@pytest.fixture(autouse=True)
def mock_keycloak_discovery(monkeypatch):
    """Unit tests must not need a live Keycloak server.

    KeycloakOpenID.auth_url() fetches the realm discovery document over
    HTTP, so stub it with a deterministic fake authorization URL.
    """
    def fake_auth_url(self, redirect_uri, scope, state):
        return (
            "http://keycloak.test/realms/test/protocol/openid-connect/auth"
            f"?redirect_uri={redirect_uri}&scope={scope}&state={state}"
        )

    monkeypatch.setattr(
        "app.services.keycloak_service.KeycloakOpenID.auth_url",
        fake_auth_url,
    )

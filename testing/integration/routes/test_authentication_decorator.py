from flask import Flask, g, jsonify
from car_dealership_api.routes import authentication_decorator
from car_dealership_api.routes.authentication_decorator import required_auth
from car_dealership_api.types.roles import Roles


def create_test_client():
    """Create a Flask client for testing authentication."""
    app = Flask(__name__)

    @app.get("/protected")
    @required_auth()
    def protected():
        return jsonify({"firebase_uid": g.firebase_uid})

    @app.get("/admin")
    @required_auth(role=Roles.ADMIN)
    def admin():
        return jsonify({"message": "Access granted"})

    return app.test_client()


def test_authenticated_user_uid(monkeypatch):
    """Check that the authenticated user's UID is accessible."""
    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {"uid": "test_uid", "role": "customer"}
    )

    client = create_test_client()

    response = client.get(
        "/protected",
        headers={"Authorization": "Bearer test_token"}
    )

    assert response.status_code == 200
    assert response.get_json()["firebase_uid"] == "test_uid"


def test_missing_authentication():
    """Check that requests without authentication are rejected."""
    client = create_test_client()

    response = client.get("/protected")

    assert response.status_code == 401


def test_invalid_token(monkeypatch):
    """Check that invalid tokens are rejected."""
    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: None
    )

    client = create_test_client()

    response = client.get(
        "/protected",
        headers={"Authorization": "Bearer invalid_token"}
    )

    assert response.status_code == 401


def test_customer_cannot_access_admin_endpoint(monkeypatch):
    """Check that customers cannot access admin endpoints."""
    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {"uid": "test_uid", "role": "customer"}
    )

    client = create_test_client()

    response = client.get(
        "/admin",
        headers={"Authorization": "Bearer test_token"}
    )

    assert response.status_code == 403


def test_admin_can_access_admin_endpoint(monkeypatch):
    """Check that admins can access admin endpoints."""
    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {"uid": "admin_uid", "role": "admin"}
    )

    client = create_test_client()

    response = client.get(
        "/admin",
        headers={"Authorization": "Bearer test_token"}
    )

    assert response.status_code == 200
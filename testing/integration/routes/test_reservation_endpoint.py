import pytest

from app import app
from car_dealership_api.routes import reservation_routes
from car_dealership_api.routes import authentication_decorator
from car_dealership_api.data.user_data_access import UserDataAccess
from car_dealership_api.data.car_data_access import CarDataAccess
from car_dealership_api.data.reservation_data_access import ReservationDataAccess
from car_dealership_api.services.reservation_service import ReservationService
from car_dealership_api.services.car_availability_observer import CarAvailabilityObserver
from testing.integration.db_test_helper import db_test
from testing.integration.data.test_car_data_access import insert_test_car


@pytest.fixture
def reservation_client(db_test, monkeypatch):
    """Prepare a test client with a temporary database."""
    db_path = str(db_test.path)

    user_data = UserDataAccess(db_path)
    car_data = CarDataAccess(db_path)
    reservation_data = ReservationDataAccess(db_path)

    user_id = user_data.create_user(
        "test_uid", "Test User", "test@example.com"
    )

    service = ReservationService(reservation_data)
    service.attach(
        CarAvailabilityObserver(car_data, reservation_data)
    )

    monkeypatch.setattr(reservation_routes, "service", service)
    monkeypatch.setattr(reservation_routes, "user_data", user_data)

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "test_uid",
            "role": "customer"
        }
    )

    car_id = insert_test_car(db_path, 1)

    return app.test_client(), user_id, car_id, db_path


HEADERS = {"Authorization": "Bearer test-token"}


def test_create_reservation_endpoint(reservation_client):
    """Check that an authenticated user can reserve a car."""
    client, user_id, car_id, db_path = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["user_id"] == user_id
    assert data["car_id"] == car_id
    assert data["reservation_status"] == "Pending"
    assert data["reservation_date"] == "2026-12-10"

    assert CarDataAccess(db_path).get_car_status(car_id) is False


def test_reservation_requires_authentication(reservation_client):
    """Check that unauthenticated requests are rejected."""
    client, _, car_id, _ = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        }
    )

    assert response.status_code == 401


def test_invalid_car_id(reservation_client):
    """Check that invalid car IDs are rejected."""
    client, _, _, _ = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": -1,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 400


def test_invalid_reservation_date(reservation_client):
    """Check that invalid reservation dates are rejected."""
    client, _, car_id, _ = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "invalid-date"
        },
        headers=HEADERS
    )

    assert response.status_code == 400


def test_reservation_user_not_found(reservation_client, monkeypatch):
    """Check that the authenticated user exists in the database."""
    client, _, car_id, _ = reservation_client

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "unknown_uid",
            "role": "customer"
        }
    )

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 404


def test_reservation_car_not_found(reservation_client):
    """Check that nonexistent cars cannot be reserved."""
    client, _, _, _ = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": 999,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 404


def test_duplicate_reservation_endpoint(reservation_client):
    """Check that the same car cannot be reserved twice."""
    client, _, car_id, _ = reservation_client

    payload = {
        "car_id": car_id,
        "reservation_date": "2026-12-10"
    }

    first_response = client.post(
        "/reservations", json=payload, headers=HEADERS
    )

    second_response = client.post(
        "/reservations", json=payload, headers=HEADERS
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_unavailable_car_endpoint(reservation_client):
    """Check that unavailable cars cannot be reserved."""
    client, _, _, db_path = reservation_client

    car_id = insert_test_car(db_path, 0)

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 409


def test_reservation_uses_authenticated_user(reservation_client):
    """Check that a supplied user ID cannot override authentication."""
    client, user_id, car_id, db_path = reservation_client

    other_user_id = UserDataAccess(db_path).create_user(
        "other_uid", "Other User", "other@example.com"
    )

    response = client.post(
        "/reservations",
        json={
            "user_id": other_user_id,
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201
    assert response.get_json()["user_id"] == user_id


def test_admin_can_confirm_reservation(reservation_client, monkeypatch):
    """Check that an administrator can confirm a reservation."""

    client, _, car_id, db_path = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201

    reservation_id = response.get_json()["reservation_id"]

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "test_uid",
            "role": "admin"
        }
    )

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Confirmed"},
        headers=HEADERS
    )

    assert response.status_code == 200
    assert response.get_json()["reservation_status"] == "Confirmed"

    saved = ReservationDataAccess(db_path).get_reservation_by_id(
        reservation_id
    )

    assert saved["reservation_status"] == "Confirmed"
    assert CarDataAccess(db_path).get_car_status(car_id) is False


def test_admin_can_cancel_reservation(reservation_client, monkeypatch):
    """Check that cancelling a reservation makes the car available."""

    client, _, car_id, db_path = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201

    reservation_id = response.get_json()["reservation_id"]

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "test_uid",
            "role": "admin"
        }
    )

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Cancelled"},
        headers=HEADERS
    )

    assert response.status_code == 200
    assert response.get_json()["reservation_status"] == "Cancelled"

    saved = ReservationDataAccess(db_path).get_reservation_by_id(
        reservation_id
    )

    assert saved["reservation_status"] == "Cancelled"
    assert CarDataAccess(db_path).get_car_status(car_id) is True


def test_customer_cannot_update_reservation(reservation_client):
    """Check that customers cannot update reservation statuses."""

    client, _, car_id, db_path = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201

    reservation_id = response.get_json()["reservation_id"]

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Confirmed"},
        headers=HEADERS
    )

    assert response.status_code == 403

    saved = ReservationDataAccess(db_path).get_reservation_by_id(
        reservation_id
    )

    assert saved["reservation_status"] == "Pending"


def test_update_reservation_requires_authentication(reservation_client):
    """Check that unauthenticated status updates are rejected."""

    client, _, car_id, db_path = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201

    reservation_id = response.get_json()["reservation_id"]

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Confirmed"}
    )

    assert response.status_code == 401

    saved = ReservationDataAccess(db_path).get_reservation_by_id(
        reservation_id
    )

    assert saved["reservation_status"] == "Pending"


def test_invalid_reservation_status(reservation_client, monkeypatch):
    """Check that invalid reservation statuses are rejected."""

    client, _, car_id, db_path = reservation_client

    response = client.post(
        "/reservations",
        json={
            "car_id": car_id,
            "reservation_date": "2026-12-10"
        },
        headers=HEADERS
    )

    assert response.status_code == 201

    reservation_id = response.get_json()["reservation_id"]

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "test_uid",
            "role": "admin"
        }
    )

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Completed"},
        headers=HEADERS
    )

    assert response.status_code == 400

    saved = ReservationDataAccess(db_path).get_reservation_by_id(
        reservation_id
    )

    assert saved["reservation_status"] == "Pending"


def test_update_missing_reservation(reservation_client, monkeypatch):
    """Check that a nonexistent reservation cannot be updated."""

    client, _, _, _ = reservation_client

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "test_uid",
            "role": "admin"
        }
    )

    response = client.patch(
        "/reservations/999",
        json={"reservation_status": "Confirmed"},
        headers=HEADERS
    )

    assert response.status_code == 404


def test_conflicting_reservation_reactivation_endpoint(
    reservation_client, monkeypatch
):
    """Check that reactivation is rejected if the car is reserved."""

    client, _, car_id, db_path = reservation_client

    payload = {
        "car_id": car_id,
        "reservation_date": "2026-12-10"
    }

    response = client.post(
        "/reservations", json=payload, headers=HEADERS
    )

    assert response.status_code == 201

    reservation_id = response.get_json()["reservation_id"]

    monkeypatch.setattr(
        authentication_decorator,
        "verify_token",
        lambda token: {
            "uid": "test_uid",
            "role": "admin"
        }
    )

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Cancelled"},
        headers=HEADERS
    )

    assert response.status_code == 200

    response = client.post(
        "/reservations", json=payload, headers=HEADERS
    )

    assert response.status_code == 201

    response = client.patch(
        f"/reservations/{reservation_id}",
        json={"reservation_status": "Confirmed"},
        headers=HEADERS
    )

    assert response.status_code == 409

    saved = ReservationDataAccess(db_path).get_reservation_by_id(
        reservation_id
    )

    assert saved["reservation_status"] == "Cancelled"
    assert CarDataAccess(db_path).get_car_status(car_id) is False

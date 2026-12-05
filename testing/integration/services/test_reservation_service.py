import pytest
from unittest.mock import Mock

from car_dealership_api.data.car_data_access import CarDataAccess
from car_dealership_api.data.user_data_access import UserDataAccess
from car_dealership_api.data.reservation_data_access import ReservationDataAccess
from car_dealership_api.services.reservation_service import ReservationService
from car_dealership_api.services.car_availability_observer import CarAvailabilityObserver
from testing.integration.db_test_helper import db_test
from testing.integration.data.test_car_data_access import insert_test_car


@pytest.fixture
def reservation_setup(db_test):
    """Prepare the database, service and observer for testing."""

    db_path = str(db_test.path)

    user_data = UserDataAccess(db_path)
    car_data = CarDataAccess(db_path)
    reservation_data = ReservationDataAccess(db_path)

    user_id = user_data.create_user(
        "test_uid", "Test User", "test@example.com"
    )

    service = ReservationService(reservation_data)

    observer = CarAvailabilityObserver(
        car_data, reservation_data
    )

    service.attach(observer)

    return service, car_data, reservation_data, user_id, db_path


def test_create_reservation(reservation_setup):
    """Check that a reservation is created successfully."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    car_id = insert_test_car(db_path, 1)

    reservation = service.create_reservation(
        user_id, car_id, "2026-12-10"
    )

    assert reservation["user_id"] == user_id
    assert reservation["car_id"] == car_id
    assert reservation["reservation_status"] == "Pending"

    saved = reservation_data.get_reservation_by_id(
        reservation["reservation_id"]
    )

    assert saved is not None
    assert car_data.get_car_status(car_id) is False


def test_unavailable_car_cannot_be_reserved(reservation_setup):
    """Check that an unavailable car cannot be reserved."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    car_id = insert_test_car(db_path, 0)

    with pytest.raises(ValueError, match="Car is not available"):
        service.create_reservation(
            user_id, car_id, "2026-12-10"
        )

    assert reservation_data.has_active_reservation(car_id) is False


def test_missing_car_cannot_be_reserved(reservation_setup):
    """Check that a nonexistent car cannot be reserved."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    with pytest.raises(LookupError, match="Car not found"):
        service.create_reservation(
            user_id, 999, "2026-12-10"
        )


def test_duplicate_reservation_is_rejected(reservation_setup):
    """Check that an already reserved car cannot be reserved again."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    car_id = insert_test_car(db_path, 1)

    service.create_reservation(
        user_id, car_id, "2026-12-10"
    )

    with pytest.raises(ValueError, match="Car is not available"):
        service.create_reservation(
            user_id, car_id, "2026-12-11"
        )


def test_reservation_rolls_back_when_observer_fails(reservation_setup):
    """Check that database changes are rolled back if an observer fails."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    car_id = insert_test_car(db_path, 1)

    failing_observer = Mock()
    failing_observer.update.side_effect = RuntimeError("Observer failed")

    service.attach(failing_observer)

    with pytest.raises(RuntimeError, match="Observer failed"):
        service.create_reservation(
            user_id, car_id, "2026-12-10"
        )

    assert car_data.get_car_status(car_id) is True
    assert reservation_data.has_active_reservation(car_id) is False

def test_cancelled_reservation_can_be_reactivated(reservation_setup):
    """Check that a cancelled reservation can be reactivated."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    car_id = insert_test_car(db_path, 1)

    reservation = service.create_reservation(
        user_id, car_id, "2026-12-10"
    )

    reservation_id = reservation["reservation_id"]

    assert service.update_reservation_status(
        reservation_id, "Cancelled"
    ) is True

    assert car_data.get_car_status(car_id) is True

    assert service.update_reservation_status(
        reservation_id, "Confirmed"
    ) is True

    saved = reservation_data.get_reservation_by_id(reservation_id)

    assert saved["reservation_status"] == "Confirmed"
    assert car_data.get_car_status(car_id) is False


def test_conflicting_reservation_reactivation_is_rejected(reservation_setup):
    """Check that a cancelled reservation cannot be reactivated if the car is reserved."""

    service, car_data, reservation_data, user_id, db_path = reservation_setup

    car_id = insert_test_car(db_path, 1)

    reservation = service.create_reservation(
        user_id, car_id, "2026-12-10"
    )

    reservation_id = reservation["reservation_id"]

    service.update_reservation_status(
        reservation_id, "Cancelled"
    )

    new_reservation = service.create_reservation(
        user_id, car_id, "2026-12-11"
    )

    with pytest.raises(ValueError, match="Car is not available"):
        service.update_reservation_status(
            reservation_id, "Confirmed"
        )

    saved = reservation_data.get_reservation_by_id(reservation_id)

    assert saved["reservation_status"] == "Cancelled"

    active = reservation_data.get_reservation_by_id(
        new_reservation["reservation_id"]
    )

    assert active["reservation_status"] == "Pending"
    assert car_data.get_car_status(car_id) is False
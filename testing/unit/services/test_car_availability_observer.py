from unittest.mock import Mock
from car_dealership_api.services.car_availability_observer import (
    CarAvailabilityObserver
)


def test_pending_reservation_makes_car_unavailable():
    car_data_access = Mock()
    reservation_data_access = Mock()

    observer = CarAvailabilityObserver(
        car_data_access,
        reservation_data_access
    )

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Pending"
    }

    observer.update(reservation)

    car_data_access.update_car_status.assert_called_once_with(1, 0)

def test_confirmed_reservation_keeps_car_unavailable():
    car_data_access = Mock()
    reservation_data_access = Mock()

    observer = CarAvailabilityObserver(
        car_data_access,
        reservation_data_access
    )

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Confirmed"
    }

    observer.update(reservation)

    car_data_access.update_car_status.assert_called_once_with(1, 0)

def test_cancelled_reservation_makes_car_available():
    car_data_access = Mock()
    reservation_data_access = Mock()

    reservation_data_access.has_active_reservation.return_value = False

    observer = CarAvailabilityObserver(
        car_data_access,
        reservation_data_access
    )

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Cancelled"
    }

    observer.update(reservation)

    reservation_data_access.has_active_reservation.assert_called_once_with(1)
    car_data_access.update_car_status.assert_called_once_with(1, 1)

def test_cancelled_reservation_keeps_car_unavailable_if_active_reservation_exists():
    car_data_access = Mock()
    reservation_data_access = Mock()

    reservation_data_access.has_active_reservation.return_value = True

    observer = CarAvailabilityObserver(
        car_data_access,
        reservation_data_access
    )

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Cancelled"
    }

    observer.update(reservation)

    reservation_data_access.has_active_reservation.assert_called_once_with(1)
    car_data_access.update_car_status.assert_not_called()
from unittest.mock import Mock
from car_dealership_api.services.reservation_service import ReservationService


def test_observer_receives_notification():
    service = ReservationService()
    observer = Mock()

    service.attach(observer)

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Confirmed"
    }

    service.notify(reservation)

    observer.update.assert_called_once_with(reservation)

def test_detached_observer_receives_no_notification():
    service = ReservationService()
    observer = Mock()

    service.attach(observer)
    service.detach(observer)

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Confirmed"
    }

    service.notify(reservation)

    observer.update.assert_not_called()

def test_observer_cannot_be_registered_twice():
    service = ReservationService()
    observer = Mock()

    service.attach(observer)
    service.attach(observer)

    reservation = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Confirmed"
    }

    service.notify(reservation)

    observer.update.assert_called_once_with(reservation)
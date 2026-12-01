import pytest
from contextlib import nullcontext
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


def test_status_change_notifies_observer():
    data_access = Mock()
    connection = Mock()

    data_access.get_reservation_by_id.return_value = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Pending"
    }

    data_access.update_reservation_status.return_value = True

    service = ReservationService(
        data_access,
        transaction_factory=lambda: nullcontext(connection)
    )

    observer = Mock()
    service.attach(observer)

    result = service.update_reservation_status(1, "Confirmed")

    assert result is True

    data_access.get_reservation_by_id.assert_called_once_with(
        1, conn=connection
    )

    data_access.update_reservation_status.assert_called_once_with(
        1, "Confirmed", conn=connection
    )

    observer.update.assert_called_once_with({
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Confirmed"
    }, conn=connection)


def test_failed_status_change_does_not_notify_observer():
    data_access = Mock()
    connection = Mock()

    data_access.get_reservation_by_id.return_value = {
        "reservation_id": 1,
        "car_id": 1,
        "reservation_status": "Pending"
    }

    data_access.update_reservation_status.return_value = False

    service = ReservationService(
        data_access,
        transaction_factory=lambda: nullcontext(connection)
    )

    observer = Mock()
    service.attach(observer)

    result = service.update_reservation_status(1, "Confirmed")

    assert result is False
    observer.update.assert_not_called()


def test_missing_reservation_does_not_notify_observer():
    data_access = Mock()
    connection = Mock()

    data_access.get_reservation_by_id.return_value = None

    service = ReservationService(
        data_access,
        transaction_factory=lambda: nullcontext(connection)
    )

    observer = Mock()
    service.attach(observer)

    result = service.update_reservation_status(999, "Confirmed")

    assert result is False
    data_access.update_reservation_status.assert_not_called()
    observer.update.assert_not_called()


def test_invalid_reservation_status():
    data_access = Mock()
    transaction_factory = Mock()

    service = ReservationService(
        data_access,
        transaction_factory=transaction_factory
    )

    observer = Mock()
    service.attach(observer)

    with pytest.raises(ValueError, match="Invalid reservation status"):
        service.update_reservation_status(1, "Invalid")

    transaction_factory.assert_not_called()
    data_access.update_reservation_status.assert_not_called()
    observer.update.assert_not_called()
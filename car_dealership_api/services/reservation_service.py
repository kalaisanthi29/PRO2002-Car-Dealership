from car_dealership_api.data.car_data_access import CarDataAccess
from car_dealership_api.data.db import transaction
from car_dealership_api.data.reservation_data_access import ReservationDataAccess


class ReservationService:
    """Handles reservation business logic and observer notifications."""

    def __init__(self, reservation_data_access=None, transaction_factory=None):
        self.reservation_data_access = (
            reservation_data_access or ReservationDataAccess()
        )
        self.transaction_factory = transaction_factory or (
            lambda: transaction(self.reservation_data_access.db_path)
        )
        self._observers = []

    def attach(self, observer):
        """Register an observer to receive notifications."""
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer):
        """Remove a registered observer."""
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, reservation, conn=None):
        """Notify all registered observers of a reservation change."""
        for observer in self._observers:
            if conn is None:
                observer.update(reservation)
            else:
                observer.update(reservation, conn=conn)

    def create_reservation(self, user_id, car_id, reservation_date):
        """Create a reservation and notify observers."""

        car_data_access = CarDataAccess(
            self.reservation_data_access.db_path
        )

        with self.transaction_factory() as conn:
            car_status = car_data_access.get_car_status(
                car_id, conn=conn
            )

            if car_status is None:
                raise LookupError("Car not found")

            if not car_status or self.reservation_data_access.has_active_reservation(
                car_id, conn=conn
            ):
                raise ValueError("Car is not available")

            reservation_id = self.reservation_data_access.create_reservation(
                user_id, car_id, reservation_date, conn=conn
            )

            reservation = self.reservation_data_access.get_reservation_by_id(
                reservation_id, conn=conn
            )

            self.notify(reservation, conn=conn)

            return reservation

    def update_reservation_status(self, reservation_id, status):
        """Update a reservation and notify observers in one transaction."""
        if status not in ("Pending", "Confirmed", "Cancelled"):
            raise ValueError("Invalid reservation status")

        with self.transaction_factory() as conn:
            reservation = self.reservation_data_access.get_reservation_by_id(
                reservation_id, conn=conn
            )

            if reservation is None:
                return False

            if reservation["reservation_status"] == status:
                return True

            if reservation["reservation_status"] == "Cancelled" and status in ("Pending", "Confirmed"):
                car_id = reservation["car_id"]

                car_data_access = CarDataAccess(
                self.reservation_data_access.db_path
                )

                if not car_data_access.get_car_status(
                    car_id, conn=conn
                ) or self.reservation_data_access.has_active_reservation(
                    car_id, conn=conn
                ):
                    raise ValueError("Car is not available")

            updated = self.reservation_data_access.update_reservation_status(
                reservation_id, status, conn=conn
            )

            if updated:
                reservation["reservation_status"] = status
                self.notify(reservation, conn=conn)

            return updated
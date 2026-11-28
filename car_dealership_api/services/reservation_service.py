from car_dealership_api.data.reservation_data_access import ReservationDataAccess


class ReservationService:
    """Handles reservation business logic and observer notifications."""

    def __init__(self, reservation_data_access=None):
        self.reservation_data_access = (
            reservation_data_access or ReservationDataAccess()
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

    def notify(self, reservation):
        """Notify all registered observers of a reservation change."""
        for observer in self._observers:
            observer.update(reservation)

    def update_reservation_status(self, reservation_id, status):
        """Update a reservation and notify observers of changes."""
        if status not in ("Pending", "Confirmed", "Cancelled"):
            raise ValueError("Invalid reservation status")

        reservation = self.reservation_data_access.get_reservation_by_id(
            reservation_id
        )

        if reservation is None:
            return False

        if reservation["reservation_status"] == status:
            return True

        updated = self.reservation_data_access.update_reservation_status(
            reservation_id, status
        )

        if updated:
            reservation["reservation_status"] = status
            self.notify(reservation)

        return updated
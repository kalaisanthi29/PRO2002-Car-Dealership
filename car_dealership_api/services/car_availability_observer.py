from car_dealership_api.data.car_data_access import CarDataAccess
from car_dealership_api.data.reservation_data_access import ReservationDataAccess


class CarAvailabilityObserver:
    """Observes reservation changes affecting car availability."""

    def __init__(self, car_data_access=None, reservation_data_access=None):
        self.car_data_access = car_data_access or CarDataAccess()
        self.reservation_data_access = (
            reservation_data_access or ReservationDataAccess()
        )

    def update(self, reservation, conn=None):
        """Update car availability based on reservation status."""
        car_id = reservation["car_id"]
        status = reservation["reservation_status"]

        connection_args = {"conn": conn} if conn is not None else {}

        if status in ("Pending", "Confirmed"):
            updated = self.car_data_access.update_car_status(
                car_id, 0, **connection_args
            )

            if not updated:
                raise RuntimeError("Failed to update car availability")

        elif status == "Cancelled":
            if not self.reservation_data_access.has_active_reservation(
                car_id, **connection_args
            ):
                updated = self.car_data_access.update_car_status(
                    car_id, 1, **connection_args
                )

                if not updated:
                    raise RuntimeError("Failed to update car availability")
from car_dealership_api.data.car_data_access import CarDataAccess
from car_dealership_api.data.reservation_data_access import ReservationDataAccess


class CarAvailabilityObserver:
    """Observes reservation changes affecting car availability."""

    def __init__(self, car_data_access=None, reservation_data_access=None):
        self.car_data_access = (
            car_data_access or CarDataAccess()
        )
        self.reservation_data_access = (
            reservation_data_access or ReservationDataAccess()
        )

    def update(self, reservation):
        """Update car availability based on reservation status."""
        car_id = reservation["car_id"]
        status = reservation["reservation_status"]

        if status in ("Pending", "Confirmed"):
            self.car_data_access.update_car_status(car_id, 0)

        elif status == "Cancelled":
            if not self.reservation_data_access.has_active_reservation(car_id):
                self.car_data_access.update_car_status(car_id, 1)
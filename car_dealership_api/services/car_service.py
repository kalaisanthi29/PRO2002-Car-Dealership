"""The business logic for cars"""
from car_dealership_api.data.car_data_access import CarDataAccess

cars = CarDataAccess()
class CarService:
    """Handles the business logic for the cars"""

    def __init__(self, car_data_access):
        """Initializes the service with the data access"""
        self.car_data_access = car_data_access

    def get_all_cars(self):
        """Return all cars that are in the dealership"""
        return cars.get_all_cars()

    def get_car_by_id(self, car_id):
        """Return a car by its car_id"""
        return cars.get_car_by_id(car_id)

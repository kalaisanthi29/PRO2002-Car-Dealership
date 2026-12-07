"""Car model in the dealership system"""
class Car:
    """Represents a car in the car dealership system"""

    def __init__(self, car_id, car_brand, car_model,
        car_year, car_mileage, fuel_type, price, car_status):
        """Initialize a car with its attributes"""
        self.car_id = car_id
        self.car_brand = car_brand
        self.car_model = car_model
        self.car_year = car_year
        self.car_mileage = car_mileage
        self.fuel_type = fuel_type
        self.price = price
        self.car_status = car_status

    def display_cars(self) -> dict:
        """
        Returns a dictionary with limited information on the cars to display
        Purpose: Used with endpoint where all cars are displayed
        """
        return {
            "car_id": self.car_id,
            "car_brand":self.car_brand,
            "car_model":self.car_model,
            "car_year":self.car_year
        }

    def display_car(self) -> dict:
        """
        Returns a dictionary with all the information on car to display
        Purpose: Used with endpoint where only one car are displayed
        """
        return {
            "car_id": self.car_id,
            "car_brand":self.car_brand,
            "car_model":self.car_model,
            "car_year":self.car_year,
            "car_mileage":self.car_mileage,
            "fuel_type":self.fuel_type,
            "price":self.price,
            "car_status":self.car_status
        }

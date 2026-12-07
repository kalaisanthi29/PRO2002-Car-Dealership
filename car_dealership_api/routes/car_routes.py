"""The cars API endpoints in the dealership"""
from flask import Blueprint, jsonify
from car_dealership_api.services.car_service import CarService
from car_dealership_api.data.car_data_access import CarDataAccess

car_bp = Blueprint("cars", __name__, url_prefix="/cars")

car_service = CarService(CarDataAccess)

@car_bp.get("")
def get_all_cars():
    """Returns a json response with the limited information on the cars"""
    cars = car_service.get_all_cars()

    return jsonify([car.display_cars() for car in cars]), 200

@car_bp.get("/<int:car_id>")
def get_car_by_id(car_id):
    """Returns a json response with all the information on a car"""
    car = car_service.get_car_by_id(car_id)

    if car is None:
        return jsonify({"Error": "No car in our system found with that id"}), 404

    return jsonify(car.display_car()), 200

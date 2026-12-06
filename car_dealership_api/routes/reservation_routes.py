"""Reservation routes for the car dealership."""

from datetime import date
from flask import Blueprint, request, jsonify, g

from car_dealership_api.data.car_data_access import CarDataAccess
from car_dealership_api.data.user_data_access import UserDataAccess
from car_dealership_api.data.reservation_data_access import ReservationDataAccess
from car_dealership_api.services.reservation_service import ReservationService
from car_dealership_api.services.car_availability_observer import CarAvailabilityObserver
from car_dealership_api.routes.authentication_decorator import required_auth
from car_dealership_api.types.roles import Roles


reservation_bp = Blueprint(
    "reservations", __name__, url_prefix="/reservations"
)

reservation_data = ReservationDataAccess()
user_data = UserDataAccess()

service = ReservationService(reservation_data)

# Register the observer to update car availability when reservations change.
service.attach(
    CarAvailabilityObserver(CarDataAccess(), reservation_data)
)


@reservation_bp.post("")
@required_auth()
def create_reservation():
    """
    Create a reservation for an authenticated user.

    Validate the request and return the reservation details
    if the car is available.
    """

    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({"Error": "Invalid request body"}), 400

    car_id = payload.get("car_id")
    reservation_date = payload.get("reservation_date")

    if type(car_id) is not int or car_id <= 0:
        return jsonify({"Error": "Invalid car ID"}), 400

    # Validate the date and ensure it follows the YYYY-MM-DD format.
    try:
        parsed_date = date.fromisoformat(reservation_date)

        if parsed_date.isoformat() != reservation_date:
            raise ValueError

    except (ValueError, TypeError):
        return jsonify({
            "Error": "Reservation date must use YYYY-MM-DD"
        }), 400

    # Use the authenticated Firebase UID to identify the database user.
    user_id = user_data.get_user_id_by_firebase_uid(
        g.firebase_uid
    )

    if user_id is None:
        return jsonify({"Error": "User not found"}), 404

    try:
        reservation = service.create_reservation(
            user_id, car_id, reservation_date
        )

        # Convert the date object to a string for the JSON response.
        reservation["reservation_date"] = (
            reservation["reservation_date"].isoformat()
        )

        return jsonify(reservation), 201

    except LookupError as error:
        return jsonify({"Error": str(error)}), 404

    except ValueError as error:
        return jsonify({"Error": str(error)}), 409


@reservation_bp.patch("/<int:reservation_id>")
@required_auth(role=Roles.ADMIN)
def update_reservation_status(reservation_id):
    """
    Update a reservation status as an administrator.

    Validate the requested status and return the updated
    reservation ID and status if successful.
    """

    payload = request.get_json(silent=True)

    if not isinstance(payload, dict):
        return jsonify({"Error": "Invalid request body"}), 400

    status = payload.get("reservation_status")

    if status not in ("Pending", "Confirmed", "Cancelled"):
        return jsonify({"Error": "Invalid reservation status"}), 400

    try:
        updated = service.update_reservation_status(
            reservation_id, status
        )

        if not updated:
            return jsonify({"Error": "Reservation not found"}), 404

        return jsonify({
            "reservation_id": reservation_id,
            "reservation_status": status
        }), 200

    except ValueError as error:
        return jsonify({"Error": str(error)}), 409
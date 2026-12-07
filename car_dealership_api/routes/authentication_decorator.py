"""Authorization decorator for the API endpoints"""
from functools import wraps
from flask import request, jsonify, g
from car_dealership_api.auth.firebase_token_auth import verify_token
from car_dealership_api.types.roles import Roles

def required_auth(role:Roles | None = None):
    """Authorization decorator to protect endpoints"""

    def wrapper(fn):
        @wraps(fn)
        def auth_decorated(*args, **kwargs):

            header = request.headers.get("Authorization", "")

            if not header.startswith("Bearer "):
                return jsonify({"Error": "Missing the authorization bearer"}), 401

            token = header.removeprefix("Bearer ").strip()

            claims = verify_token(token)

            if not claims:
                return jsonify({"Error": "Missing or invalid token"}), 401

            if role and claims.get("role") != role.value:
                return jsonify({"Error": "Access denied: no permission"}), 403

            g.firebase_uid = claims["uid"]

            return fn(*args, **kwargs)

        return auth_decorated

    return wrapper

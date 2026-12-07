from flask import Flask
from car_dealership_api.routes.car_routes import car_bp
from car_dealership_api.routes.user_routes import user_registration_bp
from car_dealership_api.routes.user_routs import user_registration_bp
from car_dealership_api.routes.reservation_routes import reservation_bp
from car_dealership_api.auth.firebase_token_auth import initialize_firebase

app = Flask(__name__)
initialize_firebase()
app.register_blueprint(car_bp)
app.register_blueprint(user_registration_bp)
app.register_blueprint(reservation_bp)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
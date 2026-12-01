from flask import Flask
from car_dealership_api.routes.car_routes import car_bp
from car_dealership_api.routes.user_routs import user_registration_bp

app = Flask(__name__)
app.register_blueprint(car_bp)
app.register_blueprint(user_registration_bp)


if __name__ == "__main__":
    app.run(debug=True)
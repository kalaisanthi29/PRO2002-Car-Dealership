from contextlib import closing
from car_dealership_api.data.db import connect
from car_dealership_api.data.car_data_access import CarDataAccess
from testing.integration.db_test_helper import db_test


def insert_test_car(db_path, status):
    """Insert a car into the test database."""
    with closing(connect(db_path)) as conn, conn:
        cursor = conn.execute(
            """
            INSERT INTO cars (
                car_brand, car_model, car_year,
                car_mileage, fuel_type, price, car_status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            ("Toyota", "Corolla", 2022, 25000,
             "Petrol", 200000, status)
        )

        return cursor.lastrowid


def test_get_available_car_status(db_test):
    """Check that an available car returns True."""
    db_path = str(db_test.path)
    car_data = CarDataAccess(db_path)
    car_id = insert_test_car(db_path, 1)

    assert car_data.get_car_status(car_id) is True


def test_get_unavailable_car_status(db_test):
    """Check that an unavailable car returns False."""
    db_path = str(db_test.path)
    car_data = CarDataAccess(db_path)
    car_id = insert_test_car(db_path, 0)

    assert car_data.get_car_status(car_id) is False


def test_get_missing_car_status(db_test):
    """Check that a missing car returns None."""
    car_data = CarDataAccess(str(db_test.path))

    assert car_data.get_car_status(999) is None
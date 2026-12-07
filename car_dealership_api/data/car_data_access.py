"""Car database operations"""
from contextlib import closing
from car_dealership_api.data.db import connect
from car_dealership_api.models.car import Car

class CarDataAccess:
    """Handles reading and writing operations for cars"""

    def __init__(self, db_path=None):
        """Initialize the database connection path."""
        self.db_path = db_path

    def get_all_cars(self):
        """Retrieve all cars from the database as Car objects."""
        with closing(connect(self.db_path)) as conn, conn:
            cursor = conn.execute("SELECT * FROM cars")
            rows = cursor.fetchall()

        return [Car(**dict(row)) for row in rows]
    def get_car_status(self, car_id, conn=None):
        """Retrieve a car's availability status."""

        if conn is None:
            with closing(connect(self.db_path)) as connection:
                return self.get_car_status(car_id, connection)

        cursor = conn.execute(
            "SELECT car_status FROM cars WHERE car_id = ?",
            (car_id,)
        )

        row = cursor.fetchone()

        return bool(row["car_status"]) if row else None

    def get_car_by_id(self, car_id: int):
        """Retrieves a cars by its car_id from the database"""
        with closing(connect(self.db_path)) as conn, conn:
            cursor = conn.execute("SELECT * FROM cars WHERE car_id = ?",
            (car_id, ),)
            row = cursor.fetchone()
        return Car(**dict(row)) if row is not None else None

    def update_car_status(self, car_id, status, conn=None):
        """Update a car's availability status."""

        if conn is None:
            with closing(connect(self.db_path)) as connection, connection:
                return self.update_car_status(
                    car_id, status, connection
                )

        cursor = conn.execute(
            """
            UPDATE cars
            SET car_status = ?
            WHERE car_id = ?
            """,
            (status, car_id)
        )

        return cursor.rowcount > 0

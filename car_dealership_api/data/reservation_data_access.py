"""Manage database operations for reservations."""

from contextlib import closing
from .db import connect


class ReservationDataAccess:
    """Handles database operations for reservations."""

    def __init__(self, db_path=None):
        """Initialise the database path for reservation operations."""
        self.db_path = db_path

    def create_reservation(self, user_id, car_id, reservation_date, conn=None):
        """Create a new reservation and return its ID."""

        # Open a connection if one has not already been provided.
        if conn is None:
            with closing(connect(self.db_path)) as connection, connection:
                return self.create_reservation(
                    user_id, car_id, reservation_date, connection
                )

        cursor = conn.execute(
            """
            INSERT INTO reservations
            (user_id, car_id, reservation_date)
            VALUES (?, ?, ?)
            """,
            (user_id, car_id, reservation_date)
        )

        return cursor.lastrowid

    def get_reservation_by_id(self, reservation_id, conn=None):
        """Retrieve a reservation by ID, or return None if not found."""
        if conn is None:
            with closing(connect(self.db_path)) as connection, connection:
                return self.get_reservation_by_id(
                    reservation_id, connection
                )

        cursor = conn.execute(
            """
            SELECT * FROM reservations
            WHERE reservation_id = ?
            """,
            (reservation_id,)
        )

        row = cursor.fetchone()
        return dict(row) if row else None

    def update_reservation_status(self, reservation_id, status, conn=None):
        """Update a reservation status and return whether a row was updated."""
        if conn is None:
            with closing(connect(self.db_path)) as connection, connection:
                return self.update_reservation_status(
                    reservation_id, status, connection
                )

        cursor = conn.execute(
            """
            UPDATE reservations
            SET reservation_status = ?
            WHERE reservation_id = ?
            """,
            (status, reservation_id)
        )

        return cursor.rowcount > 0

    def has_active_reservation(self, car_id, conn=None):
        """
        Check whether a car has an active reservation.

        Pending and confirmed reservations are considered active.
        Cancelled reservations are not included.
        """
        if conn is None:
            with closing(connect(self.db_path)) as connection, connection:
                return self.has_active_reservation(
                    car_id, connection
                )

        cursor = conn.execute(
            """
            SELECT 1 FROM reservations
            WHERE car_id = ?
            AND reservation_status IN ('Pending', 'Confirmed')
            LIMIT 1
            """,
            (car_id,)
        )

        return cursor.fetchone() is not None
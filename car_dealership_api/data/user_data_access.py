"""Handles data access for users in the database"""
from car_dealership_api.data.db import connect
from car_dealership_api.types.roles import Roles
class UserDataAccess:
    """Handles database operations for user data"""

    def __init__(self, db_path: str |None = None):
        """initialize data access"""
        self. _db_path = db_path

    # Remove
    def get_user_by_email (self, email:str) -> str | None:
        """Get user email from DB, returns None if not in DB"""
        with connect(self._db_path) as conn:
            cursor = conn.execute(
                "SELECT email FROM users WHERE email = ?",
                (email,)
            )
            #Using fetchone to return one row
            row = cursor.fetchone()
        return row ["email"] if row else None


    def create_user(self, firebase_uid:str, name:str, email:str) -> int | None:
        """Inserting a new user to the User table in dealership db"""

        conn = connect(self._db_path)

        try:
            with conn:
                cursor = conn.execute(
                    "INSERT INTO users (firebase_uid, name, email) VALUES (?, ?, ?)",
                    (firebase_uid, name, email)
                )
            return cursor.lastrowid
        finally:
            conn.close()

    def update_user_role(self, firebase_uid:str, role:Roles):
        """Updating a user role in the dealership db"""

        conn = connect(self._db_path)

        try:
            with conn:
                cursor = conn.execute(
                    "UPDATE users SET role = ? WHERE firebase_uid = ?",
                    (role.value, firebase_uid)
                )
            if cursor.rowcount == 0:
                raise ValueError("User not found in database")
        finally:
            conn.close()

    def get_role(self, firebase_uid: str) -> Roles:
        """Gets the user role from the database"""

        conn = connect(self._db_path)

        try:
            cursor = conn.execute(
             "SELECT role FROM users WHERE firebase_uid = ?",
             (firebase_uid,)
            )
            user = cursor.fetchone()

            if user is None:
                raise ValueError("No user with that firebase uid!")
            return Roles(user["role"])
        finally:
            conn.close()

    def get_user_id_by_firebase_uid(self, firebase_uid: str) -> int | None:
        """Retrieve the database user ID using the Firebase UID."""

        conn = connect(self._db_path)

        try:
            cursor = conn.execute(
                "SELECT user_id FROM users WHERE firebase_uid = ?",
                (firebase_uid,)
            )
            user = cursor.fetchone()

            return user["user_id"] if user else None
        finally:
            conn.close()

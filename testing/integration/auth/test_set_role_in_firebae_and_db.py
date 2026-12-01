"""Test for updated user role in the database and firebase"""
from car_dealership_api.auth.firebase_token_auth import auth, initialize_firebase
from car_dealership_api.data.db import connect
from car_dealership_api.types.roles import Roles

def test_update_and_set_user_role_to_admin():
    """
    Checks that the users firebase_uid is updated to admin in firebase and db
    This uses the production database and firebase to check and confirm the update
    """

    # Paste in the firebase uid to test the role
    firebase_uid = input("Input firebase_uid for test: ")

    #Initialize firebase connection
    initialize_firebase()

    # Gets firebase uid and custom claims
    # This is after the update run in the manual script: set_system_role
    user = auth.get_user(firebase_uid)
    claims = user.custom_claims

    # Gets the email for the user for better readability and conformation
    email = user.email

    assert claims.get("role") == Roles.ADMIN.value
    print(email,"is assigned", claims)

    # Connect to the production database
    conn = connect()

    try:
        cursor = conn.execute(
            "SELECT role FROM users WHERE firebase_uid = ?",
            (firebase_uid,)
        )
        user_db = cursor.fetchone()

        # Checks that the user i not none and the is assigned admin
        assert user_db is not None
        assert user_db[0] == Roles.ADMIN.value
        print("Role in database:", user_db["role"])

    finally:
        conn.close()

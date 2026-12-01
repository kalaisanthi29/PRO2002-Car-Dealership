"""
Manual script to assign the admin role to a firebase user
The update affects the users role in Firebase authentication and the database
"""
from car_dealership_api.auth.firebase_token_auth import auth, initialize_firebase
from car_dealership_api.data.user_data_access import UserDataAccess
from car_dealership_api.types.roles import Roles

class SetRole:
    """Assigns the the admin role on Firebase and database"""

    def __init__(self):
        """initializes Firebase and database access"""
        initialize_firebase()
        self.user_data_access = UserDataAccess()

    def set_admin_role(self):
        """Assigns the admin role to a user by input in firebase and the database"""

        uid = input("Paste the firebase uid of the user:").strip()

        # This sets the admin role as a firebase custom claims
        auth.set_custom_user_claims(uid, {"role":Roles.ADMIN.value})

        # This ensures that the user is updated in the database as well
        self.user_data_access.update_user_role(uid, Roles.ADMIN)

set_role = SetRole()
set_role.set_admin_role()

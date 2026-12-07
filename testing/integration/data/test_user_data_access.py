from car_dealership_api.data.user_data_access import UserDataAccess
from testing.integration.db_test_helper import db_test


def test_get_user_id_by_firebase_uid(db_test):
    """Check that the correct user ID is returned."""
    user_data = UserDataAccess(str(db_test.path))

    user_id = user_data.create_user(
        "test_firebase_uid",
        "Test User",
        "test@example.com"
    )

    assert user_id is not None
    assert user_data.get_user_id_by_firebase_uid(
        "test_firebase_uid"
    ) == user_id


def test_get_user_id_for_unknown_firebase_uid(db_test):
    """Check that an unknown Firebase UID returns None."""
    user_data = UserDataAccess(str(db_test.path))

    assert user_data.get_user_id_by_firebase_uid(
        "unknown_uid"
    ) is None
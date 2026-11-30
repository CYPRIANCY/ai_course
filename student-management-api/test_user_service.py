from app.modules.users.users_service import create_user
from app.database import get_connection
from app.security import verify_password


def test_create_user():

    # Test account details
    name = "Test User"
    email = "testuser@example.com"
    password = "TestPassword123!"

    # Create the user
    user = create_user(name, email, password)

    # Verify returned account information
    assert user["name"] == name
    assert user["email"] == email
    assert user["role"] == "user"

    # Confirm password hash was stored correctly
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                """
                SELECT hashed_password
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            result = cur.fetchone()

    assert result is not None

    stored_hash = result["hashed_password"]

    # Confirm the stored value is not the original password
    assert stored_hash != password

    # Confirm the correct password matches the stored hash
    assert verify_password(password, stored_hash)

    print("User registration test passed!")


if __name__ == "__main__":
    test_create_user()
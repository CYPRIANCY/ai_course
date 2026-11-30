import jwt

from app.security import (
    create_access_token,
    JWT_SECRET_KEY,
    JWT_ALGORITHM
)


def test_create_access_token():

    # Generate a token for user ID 2
    token = create_access_token(
        user_id=2,
        role="user"
    )

    # Confirm that a token was generated
    assert isinstance(token, str)
    assert len(token) > 0

    # Decode and verify the token
    decoded_token = jwt.decode(
        token,
        JWT_SECRET_KEY,
        algorithms=[JWT_ALGORITHM]
    )

    assert decoded_token["sub"] == "2"
    assert decoded_token["role"] == "user"
    assert "exp" in decoded_token

    print("JWT generation test passed!")
    print("User ID:", decoded_token["sub"])
    print("Role:", decoded_token["role"])
    print("Token expiration:", decoded_token["exp"])


if __name__ == "__main__":
    test_create_access_token()
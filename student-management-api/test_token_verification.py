from app.security import (
    create_access_token,
    verify_access_token
)


def test_token_verification():

    # Test 1: Valid token
    token = create_access_token(
        user_id=2,
        role="user"
    )

    decoded = verify_access_token(token)

    assert decoded is not None
    assert decoded["sub"] == "2"
    assert decoded["role"] == "user"

    print("Valid token accepted!")

    # Test 2: Tampered token
    parts = token.split(".")

    # Modify the payload
    tampered_token = parts[0] + "." + parts[1][:-1] + "A." + parts[2]

    decoded = verify_access_token(tampered_token)

    assert decoded is None

    print("Tampered token rejected!")

    # Test 3: Invalid token
    decoded = verify_access_token("invalid.token.value")

    assert decoded is None

    print("Invalid token rejected!")


if __name__ == "__main__":
    test_token_verification()
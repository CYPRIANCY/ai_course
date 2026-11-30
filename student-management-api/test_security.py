from app.security import hash_password, verify_password


def test_password_hashing():
    password = "MyPassword123!"

    # Hash the password
    hashed = hash_password(password)

    # The hash should not equal the original password
    assert hashed != password

    # Correct password should be accepted
    assert verify_password(password, hashed) is True

    # Incorrect password should be rejected
    assert verify_password("WrongPassword123!", hashed) is False

    print("All password hashing tests passed!")


if __name__ == "__main__":
    test_password_hashing()
from app.modules.users.users_service import authenticate_user


def test_authenticate_user():

    # Correct login credentials
    user = authenticate_user(
        email="sesugh@example.com",
        password="@sesugh1"
    )

    assert user is not None
    assert user["email"] == "sesugh@example.com"

    print("Correct login credentials accepted!")

    # Incorrect password
    user = authenticate_user(
        email="sesugh@example.com",
        password="WrongPassword123!"
    )

    assert user is None

    print("Incorrect password rejected!")

    # Non-existent email
    user = authenticate_user(
        email="unknown@example.com",
        password="AnyPassword123!"
    )

    assert user is None

    print("Unknown email rejected!")


if __name__ == "__main__":
    test_authenticate_user()
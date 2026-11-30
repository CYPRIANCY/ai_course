import psycopg

from app.database import get_connection
from app.security import hash_password, verify_password


def create_user(
    name: str,
    email: str,
    password: str
) -> dict:

    # Hash the user's password before storing it
    hashed_password = hash_password(password)

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute(
                    """
                    INSERT INTO users (
                        name,
                        email,
                        hashed_password
                    )
                    VALUES (%s, %s, %s)
                    RETURNING id, name, email, role
                    """,
                    (name, email, hashed_password)
                )

                new_user = cur.fetchone()

        return new_user

    except psycopg.errors.UniqueViolation:
        raise ValueError("A user with this email already exists")

def authenticate_user(
    email: str,
    password: str
) -> dict | None:

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                """
                SELECT id, name, email, hashed_password, role
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            user = cur.fetchone()

    # Check whether the user exists
    if user is None:
        return None

    # Verify the submitted password against the stored hash
    password_is_valid = verify_password(
        password,
        user["hashed_password"]
    )

    if not password_is_valid:
        return None

    return user
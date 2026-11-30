from fastapi import FastAPI, HTTPException, Depends
from app.dependencies import get_current_user
from pydantic import BaseModel, EmailStr
from app.database import get_connection
import psycopg

from app.modules.users.users_routes import router as users_router


app = FastAPI(title="Student Management API")

app.include_router(users_router)

# Request models
class StudentCreate(BaseModel):
    name: str
    email: EmailStr


class StudentUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# READ: Get all students
@app.get("/students")
def get_students():

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                SELECT id, name, email
                FROM students
                ORDER BY id
            """)

            students = cur.fetchall()

    return students


# READ: Get one student
@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                """
                SELECT id, name, email
                FROM students
                WHERE id = %s
                """,
                (student_id,)
            )

            student = cur.fetchone()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# CREATE: Add a student
@app.post("/students", status_code=201)
def create_student(student_data: StudentCreate):

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute(
                    """
                    INSERT INTO students (name, email)
                    VALUES (%s, %s)
                    RETURNING id, name, email
                    """,
                    (student_data.name, student_data.email)
                )

                new_student = cur.fetchone()

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="A student with this email already exists"
        )

    return new_student


# UPDATE: Replace all editable student fields
@app.put("/students/{student_id}")
def update_student(student_id: int, student_data: StudentCreate):

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute(
                    """
                    UPDATE students
                    SET name = %s, email = %s
                    WHERE id = %s
                    RETURNING id, name, email
                    """,
                    (
                        student_data.name,
                        student_data.email,
                        student_id
                    )
                )

                updated_student = cur.fetchone()

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="A student with this email already exists"
        )

    if updated_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return updated_student


# PARTIAL UPDATE: Change selected student fields
@app.patch("/students/{student_id}")
def partially_update_student(
    student_id: int,
    student_data: StudentUpdate
):

    update_data = student_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=422,
            detail="Provide at least one field to update"
        )

    if any(value is None for value in update_data.values()):
        raise HTTPException(
            status_code=422,
            detail="Student name and email cannot be null"
        )

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute(
                    """
                    UPDATE students
                    SET
                        name = COALESCE(%s, name),
                        email = COALESCE(%s, email)
                    WHERE id = %s
                    RETURNING id, name, email
                    """,
                    (
                        update_data.get("name"),
                        update_data.get("email"),
                        student_id
                    )
                )

                updated_student = cur.fetchone()

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="A student with this email already exists"
        )

    if updated_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return updated_student


# DELETE: Remove a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute(
                """
                DELETE FROM students
                WHERE id = %s
                RETURNING id
                """,
                (student_id,)
            )

            deleted_student = cur.fetchone()

    if deleted_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully",
        "student_id": deleted_student["id"]
    }


@app.get("/profile")
def read_profile(
    current_user: dict = Depends(get_current_user)
):
    return {
        "message": "You are authenticated",
        "user_id": current_user["sub"],
        "role": current_user["role"]
    }
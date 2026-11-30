from fastapi import APIRouter, HTTPException, status

from app.user_models import (
    UserCreate,
    UserResponse,
    UserLogin,
    TokenResponse
)

from app.security import create_access_token

from app.modules.users.users_service import (
    create_user,
    authenticate_user
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(user_data: UserCreate):

    try:
        new_user = create_user(
            name=user_data.name,
            email=user_data.email,
            password=user_data.password
        )

        return new_user

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

@router.post(
    "/login",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK
)

def login_user(user_data: UserLogin):

    user = authenticate_user(
        email=user_data.email,
        password=user_data.password
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    access_token = create_access_token(
        user_id=user["id"],
        role=user["role"]
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
from fastapi import APIRouter, HTTPException

from app.models.user import (
    UserRegister,
    UserLogin,
)

from app.services.auth_service import (
    register_user,
    login_user,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post("/register")
def register(user: UserRegister):

    created = register_user(
        user.name,
        user.email,
        user.password,
        user.role,
    )

    if not created:
        raise HTTPException(
            status_code=400,
            detail="Email already exists",
        )

    return {
        "message": "User registered successfully"
    }


@router.post("/login")
def login(user: UserLogin):

    token = login_user(
        user.email,
        user.password,
    )

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    return {
        "access_token": token,
        "token_type": "bearer",
    }
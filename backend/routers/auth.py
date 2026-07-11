from fastapi import APIRouter, HTTPException

from backend.schemas.auth import (
    LoginRequest,
    TokenResponse
)

from backend.core.security import (
    ADMIN_USERNAME,
    ADMIN_PASSWORD,
    create_access_token
)


router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)



@router.post(
    "/login",
    response_model=TokenResponse
)
def login(

    payload: LoginRequest

):


    # Check admin credentials

    if (

        payload.username != ADMIN_USERNAME

        or

        payload.password != ADMIN_PASSWORD

    ):


        raise HTTPException(

            status_code=401,

            detail="Invalid username or password"

        )



    # Generate JWT token

    token = create_access_token(

        data={

            "sub": payload.username,

            "role": "admin"

        }

    )



    return {


        "access_token": token,

        "token_type": "bearer"

    }
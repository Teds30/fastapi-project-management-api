from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response
from fastapi.security import OAuth2PasswordRequestForm
from starlette import status

from app.core.limiter import limiter
from app.shared.providers.service_provider import get_service

from ...shared.responses import ApiResponse
from .dependencies import user_dependency
from .schemas import (
    ChangePasswordRequest,
    RefreshTokenRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from .service import AuthService

auth_router = APIRouter(prefix="/auth", tags=["auth"])


auth_service = Annotated[AuthService, Depends(get_service(AuthService))]


@auth_router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=ApiResponse[UserResponse],
)
@limiter.limit("3/minute;10/hour")
def register(
    request: Request,
    response: Response,
    body: RegisterRequest,
    service: auth_service,
):
    user = service.register(body)
    return ApiResponse(
        message="User registered successfully",
        data=UserResponse.model_validate(user),
    )


@auth_router.post("/token", response_model=TokenResponse)
@limiter.limit("5/minute;30/hour")
def login_for_access_token(
    request: Request,
    response: Response,
    service: auth_service,
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
):
    return service.login(form_data)


@auth_router.post("/change-password", status_code=status.HTTP_204_NO_CONTENT)
@limiter.limit("5/minute;20/hour")
def change_password(
    request: Request,
    response: Response,
    body: ChangePasswordRequest,
    service: auth_service,
    user: user_dependency,
):
    service.change_password(user, body)


@auth_router.post("/refresh", response_model=TokenResponse)
@limiter.limit("10/minute;60/hour")
def refresh_access_token(
    request: Request,
    response: Response,
    body: RefreshTokenRequest,
    service: auth_service,
):
    return service.refresh(body.refresh_token)


@auth_router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
@limiter.limit("10/minute;60/hour")
def logout(
    request: Request,
    response: Response,
    body: RefreshTokenRequest,
    service: auth_service,
):
    service.logout(body.refresh_token)

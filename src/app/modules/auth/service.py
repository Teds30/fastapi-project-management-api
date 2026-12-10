from datetime import timedelta, datetime, timezone
from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from starlette import status

from app.modules.users.model import User
from app.shared.services.base_service import BaseService
from ...core.security import create_access_token

from ...shared.exceptions import AppException
from ..users.repository import UserRepository
from .schemas import RegisterRequest, TokenResponse, ChangePasswordRequest, CurrentUser
from app.core.config import get_settings

password_hash = PasswordHash.recommended()


class AuthService(BaseService):
    def __init__(self, session: Session):
        super().__init__(session)
        self.user_repository = UserRepository(session)

    def register(self, request: RegisterRequest) -> User:
        if self.user_repository.find_by_email(request.email):
            raise AppException(
                message="Email already registered",
                code="EMAIL_ALREADY_REGISTERED",
                status_code=status.HTTP_409_CONFLICT,
            )

        if self.user_repository.find_by_username(request.username):
            raise AppException(
                message="Username already registered",
                code="USERNAME_ALREADY_REGISTERED",
                status_code=status.HTTP_409_CONFLICT,
            )

        try:
            instance = self.user_repository.create(
                **request.model_dump(exclude={"password"}, exclude_unset=True),
                password=password_hash.hash(request.password),
            )
            self.session.commit()
        except:
            self.session.rollback()
            raise

        return instance

    def login(
        self, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
    ) -> TokenResponse:
        user = self._authenticate_user(form_data.username, form_data.password)

        token = create_access_token(user.username, user.id, timedelta(minutes=20))

        return TokenResponse(access_token=token, token_type="bearer")

    def _authenticate_user(self, username: str, password: str) -> User:
        user = self.user_repository.find_by_username(username)
        if user is None or not password_hash.verify(password, user.password):
            raise AppException(
                message="Invalid Credentials",
                code="INVALID_CREDENTIALS",
                status_code=status.HTTP_401_UNAUTHORIZED,
            )

        return user

    def change_password(
        self, user: CurrentUser, request: ChangePasswordRequest
    ) -> None:
        user_model = self.user_repository.find_or_fail(user.id)
        if not password_hash.verify(request.old_password, user_model.password):
            raise AppException(
                message="Incorrect Password",
                status_code=status.HTTP_400_BAD_REQUEST,
                code="INVALID_CREDENTIALS",
            )

        try:
            self.user_repository.update(
                user_model, password=password_hash.hash(request.new_password)
            )

            self.session.commit()
        except:
            self.session.rollback()
            raise

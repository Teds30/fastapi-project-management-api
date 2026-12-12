from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from starlette import status

from app.core.config import get_settings
from app.core.security import (
    create_access_token,
    generate_refresh_token,
    hash_token,
    refresh_expiry,
)
from app.modules.users.model import User
from app.modules.users.repository import UserRepository
from app.shared.exceptions import AppException
from app.shared.services.base_service import BaseService

from .repository import RefreshTokenRepository
from .schemas import ChangePasswordRequest, CurrentUser, RegisterRequest, TokenResponse

password_hash = PasswordHash.recommended()


class AuthService(BaseService):
    def __init__(self, session: Session):
        super().__init__(session)
        self.user_repository = UserRepository(session)
        self.refresh_token_repository = RefreshTokenRepository(session)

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

        try:
            response = self._build_token_response(user)
            self.session.commit()
        except:
            self.session.rollback()
            raise

        return response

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

            # Cancel every active refresh token for this user
            self.refresh_token_repository.revoke_all_for_user(
                user_model.id, datetime.now(UTC)
            )

            self.session.commit()
        except:
            self.session.rollback()
            raise

    def _build_token_response(self, user: User) -> TokenResponse:
        settings = get_settings()
        access_token = create_access_token(
            user.username,
            user.id,
            timedelta(minutes=settings.access_token_expire_minutes),
        )
        refresh_token = self._issue_refresh_token(user.id)
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
        )

    def _issue_refresh_token(self, user_id: int) -> str:
        raw_token = generate_refresh_token()
        self.refresh_token_repository.create(
            user_id=user_id,
            token_hash=hash_token(raw_token),
            expires_at=refresh_expiry(),
        )
        return raw_token

    def refresh(self, raw_token: str) -> TokenResponse:
        now = datetime.now(UTC)

        stored_token = self.refresh_token_repository.find_by_hash(hash_token(raw_token))

        # 1. Unknown token
        if stored_token is None:
            raise _invalid_refresh_token()

        # 2. Already used: someone may hold a stolen copy
        if stored_token.revoked_at is not None:
            try:
                self.refresh_token_repository.revoke_all_for_user(
                    stored_token.user_id, now
                )
                self.session.commit()
            except:
                self.session.rollback()
                raise
            raise _invalid_refresh_token()

        # 3. Expired
        # Some databases (e.g. SQLite) return datetimes without a timezone.
        # We always store UTC, so treat a naive value as UTC before comparing.
        expires_at = stored_token.expires_at
        if expires_at.tzinfo is None:
            expires_at = expires_at.replace(tzinfo=UTC)

        if expires_at < now:
            raise _invalid_refresh_token()

        # Revoke and save new refresh token
        user = self.user_repository.find_or_fail(stored_token.user_id)

        try:
            stored_token.revoked_at = now
            response = self._build_token_response(user)
            self.session.commit()
        except:
            self.session.rollback()
            raise

        return response

    def logout(self, raw_token: str) -> None:
        stored = self.refresh_token_repository.find_by_hash(hash_token(raw_token))
        if stored is None or stored.revoked_at is not None:
            return

        try:
            stored.revoked_at = datetime.now(UTC)
            self.session.commit()
        except:
            self.session.rollback()
            raise


def _invalid_refresh_token() -> AppException:
    return AppException(
        message="Invalid refresh token",
        code="INVALID_REFRESH_TOKEN",
        status_code=status.HTTP_401_UNAUTHORIZED,
    )

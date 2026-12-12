import hashlib
import secrets
from datetime import UTC, datetime, timedelta

from fastapi.security import OAuth2PasswordBearer
from jose import jwt

from app.core.config import get_settings

oauth2_bearer = OAuth2PasswordBearer(
    tokenUrl="api/auth/token",
    refreshUrl="api/auth/refresh",
)


def decode_access_token(token: str) -> dict:
    settings = get_settings()
    return jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])


def create_access_token(username: str, user_id: int, expires_delta: timedelta) -> str:
    settings = get_settings()
    payload = {
        "sub": username,
        "id": user_id,
        "exp": datetime.now(UTC) + expires_delta,
    }
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def generate_refresh_token() -> str:
    return secrets.token_urlsafe(48)


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def refresh_expiry() -> datetime:
    settings = get_settings()
    return datetime.now(UTC) + timedelta(days=settings.refresh_token_expire_days)

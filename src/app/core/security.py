from datetime import timedelta, datetime, timezone

from fastapi.security import OAuth2PasswordBearer
from jose import jwt

from app.core.config import get_settings

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


def decode_access_token(token: str) -> dict:
    settings = get_settings()
    return jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])


def create_access_token(username: str, user_id: int, expires_delta: timedelta) -> str:
    settings = get_settings()
    payload = {
        "sub": username,
        "id": user_id,
        "exp": datetime.now(timezone.utc) + expires_delta,
    }
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)

from typing import Annotated

from fastapi import Depends
from jose import JWTError
from pydantic import ValidationError
from starlette import status

from app.core.security import decode_access_token, oauth2_bearer
from app.modules.auth.schemas import CurrentUser
from app.shared.exceptions import AppException


def get_current_user(
    token: Annotated[str, Depends(oauth2_bearer)],
) -> CurrentUser:
    try:
        payload = decode_access_token(token)
        return CurrentUser(username=payload["sub"], id=payload["id"])
    except (JWTError, KeyError, ValidationError):
        raise AppException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="Could not validate credentials",
            code="INVALID_CREDENTIALS",
        )


user_dependency = Annotated[CurrentUser, Depends(get_current_user)]

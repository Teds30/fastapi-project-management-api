from pydantic import BaseModel, EmailStr, Field, ConfigDict

from .utils import StrongPassword


class CurrentUser(BaseModel):
    username: str
    id: int


class RegisterRequest(BaseModel):
    first_name: str = Field(min_length=1, max_length=64)
    last_name: str = Field(min_length=1, max_length=64)
    username: str = Field(min_length=1, max_length=64)
    email: EmailStr = Field(min_length=1, max_length=64)
    password: StrongPassword


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=64)


class ChangePasswordRequest(BaseModel):
    old_password: str = Field(min_length=1, max_length=64)
    new_password: StrongPassword


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    first_name: str
    last_name: str
    username: str
    email: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str

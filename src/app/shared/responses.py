from typing import TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class ApiResponse[T](BaseModel):
    success: bool = True
    message: str = "OK"
    data: T | None = None


class PageMeta(BaseModel):
    page: int
    per_page: int
    total: int


class PaginatedResponse[T](ApiResponse[list[T]]):
    meta: PageMeta


class FieldError(BaseModel):
    field: str
    message: str


class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    code: str
    errors: list[FieldError] | None = None

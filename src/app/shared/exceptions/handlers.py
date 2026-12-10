import logging
from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded
from sqlalchemy.exc import IntegrityError
from starlette.exceptions import HTTPException

from app.shared.responses import ErrorResponse, FieldError

from . import AppException, ModelNotFound

logger = logging.getLogger(__name__)


def _error(status_code, message, code, errors=None, headers=None):
    body = ErrorResponse(message=message, code=code, errors=errors)
    return JSONResponse(body.model_dump(), status_code=status_code, headers=headers)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(RateLimitExceeded)
    async def rate_limit_error(request: Request, exc: RateLimitExceeded):
        response = _error(
            429,
            f"Rate limit exceeded: {exc.detail}",
            "TOO_MANY_REQUESTS",
        )
        # Injects Retry-After and X-RateLimit-* headers if headers_enabled=True
        return request.app.state.limiter._inject_headers(
            response, getattr(request.state, "view_rate_limit", None)
        )

    @app.exception_handler(AppException)
    async def app_error(request: Request, exc: AppException):
        return _error(exc.status_code, exc.message, exc.code)

    @app.exception_handler(ModelNotFound)
    async def model_not_found(request: Request, exc: ModelNotFound):
        return _error(exc.status_code, exc.message, exc.code)

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        code = HTTPStatus(exc.status_code).name
        return _error(exc.status_code, str(exc.detail), code, headers=exc.headers)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        # Input values are left out so passwords are never echoed back
        errors = [
            FieldError(field=".".join(map(str, e["loc"])), message=e["msg"])
            for e in exc.errors()
        ]
        return _error(422, "Validation failed", "VALIDATION_ERROR", errors)

    @app.exception_handler(IntegrityError)
    async def integrity_error(request: Request, exc: IntegrityError):
        logger.warning("Integrity error: %s", exc.orig)
        return _error(409, "Request conflicts with existing data", "CONFLICT")

    @app.exception_handler(Exception)
    async def unhandled_error(request: Request, exc: Exception):
        logger.error("Unhandled error", exc_info=exc)
        return _error(500, "Internal server error", "INTERNAL_SERVER_ERROR")

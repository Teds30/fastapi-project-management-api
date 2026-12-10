from starlette import status

from . import AppException


class ModelNotFound(AppException):
    def __init__(self, model: type):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            message=f"{model.__name__} not found",
            code="MODEL_NOT_FOUND",
        )

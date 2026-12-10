from fastapi import APIRouter
from pydantic import BaseModel

from app.modules.auth.route import auth_router
from app.shared.responses import ApiResponse

api_router = APIRouter(
    prefix="/api",
)


class HealthStatus(BaseModel):
    status: str


@api_router.get("/health", response_model=ApiResponse[HealthStatus], tags=["health"])
def health():
    return ApiResponse(data=HealthStatus(status="Healthy"))


api_router.include_router(auth_router)

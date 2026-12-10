from fastapi import FastAPI

from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.api.router import api_router
from app.core.database import engine
from app.core.limiter import limiter
from app.shared.exceptions.handlers import register_exception_handlers
from app.shared.models.base_model import BaseModel


app = FastAPI()
app.state.limiter = limiter

BaseModel.metadata.create_all(bind=engine)

app.include_router(api_router)

register_exception_handlers(app)

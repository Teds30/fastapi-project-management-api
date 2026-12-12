from fastapi import FastAPI

from app.api.router import api_router
from app.core.middleware import register_middleware
from app.core.database import engine
from app.core.limiter import limiter
from app.shared.exceptions.handlers import register_exception_handlers
from app.shared.models.base_model import BaseModel

app = FastAPI()
app.state.limiter = limiter

register_middleware(app)

BaseModel.metadata.create_all(bind=engine)

app.include_router(api_router)

register_exception_handlers(app)

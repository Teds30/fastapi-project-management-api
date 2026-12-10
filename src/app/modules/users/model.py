from sqlalchemy import Column, ForeignKey, Integer, String

from app.shared.mixins.time_stamp import TimestampMixin
from app.shared.models.base_model import BaseModel


class User(BaseModel, TimestampMixin):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    password = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    avatar_url = Column(String, default=None)

    organization_id: Column = Column(Integer, ForeignKey("organizations.id"))

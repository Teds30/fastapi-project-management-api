from sqlalchemy import Column, Integer, String

from app.shared.mixins.soft_delete import SoftDeleteMixin
from app.shared.mixins.time_stamp import TimestampMixin
from app.shared.models.base_model import BaseModel


class Organization(BaseModel, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "organizations"

    id: Column = Column(Integer, primary_key=True)
    key: Column = Column(String, unique=True)
    name: Column = Column(String)
    logo_url: Column = Column(String, default=None)

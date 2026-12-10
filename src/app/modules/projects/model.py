from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, func

from app.shared.mixins.soft_delete import SoftDeleteMixin
from app.shared.mixins.time_stamp import TimestampMixin
from app.shared.models.base_model import BaseModel


class Project(BaseModel, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)
    created_at = Column(DateTime(timezone=True), default=func.now())
    updated_at = Column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )

    organization_id = Column(Integer, ForeignKey("organizations.id"))

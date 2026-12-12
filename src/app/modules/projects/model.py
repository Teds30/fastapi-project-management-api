from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.mixins.soft_delete import SoftDeleteMixin
from app.shared.mixins.time_stamp import TimestampMixin
from app.shared.models.base_model import BaseModel


class Project(BaseModel, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(String, nullable=True)

    organization_id: Mapped[int] = mapped_column(
        ForeignKey("organizations.id"), index=True
    )

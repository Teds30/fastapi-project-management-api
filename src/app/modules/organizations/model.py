from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.mixins.soft_delete import SoftDeleteMixin
from app.shared.mixins.time_stamp import TimestampMixin
from app.shared.models.base_model import BaseModel


class Organization(BaseModel, SoftDeleteMixin, TimestampMixin):
    __tablename__ = "organizations"

    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String, unique=True)
    name: Mapped[str] = mapped_column(String)
    logo_url: Mapped[str | None] = mapped_column(String, nullable=True)

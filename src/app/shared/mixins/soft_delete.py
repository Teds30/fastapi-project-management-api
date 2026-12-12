from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, declared_attr, mapped_column


class SoftDeleteMixin:
    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        default=None,
    )

    @declared_attr
    def deleted_by(cls) -> Mapped[int | None]:
        return mapped_column(
            ForeignKey(
                "users.id",
                ondelete="SET NULL",
                use_alter=True,
                name=f"{cls.__tablename__}_deleted_by_fkey",
            ),
            nullable=True,
        )

    def soft_delete(self, user_id: int | None = None):
        self.deleted_at = datetime.now(UTC)
        self.deleted_by = user_id

    def restore(self):
        self.deleted_at = None
        self.deleted_by = None

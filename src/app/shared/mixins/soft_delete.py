from datetime import UTC, datetime

from sqlalchemy import Column, DateTime, ForeignKey
from sqlalchemy.orm import declared_attr


class SoftDeleteMixin:
    deleted_at = Column(DateTime(timezone=True), nullable=True, default=None)

    # @declared_attr is required in SQLAlchemy mixins when defining ForeignKeys
    @declared_attr
    def deleted_by(cls):
        return Column(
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

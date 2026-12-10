"""add users table

Revision ID: 331f0d5912bc
Revises: 491f803b2c79
Create Date: 2026-12-09 11:32:57.307828

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "331f0d5912bc"
down_revision: str | Sequence[str] | None = "491f803b2c79"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("username", sa.String(), unique=True),
        sa.Column("email", sa.String(), unique=True),
        sa.Column("password", sa.String()),
        sa.Column("first_name", sa.String()),
        sa.Column("last_name", sa.String()),
        sa.Column("avatar_url", sa.String()),
        sa.Column("organization_id", sa.Integer(), sa.ForeignKey("organizations.id")),
    )
    op.create_index("ix_users_id", "users", ["id"])
    op.create_foreign_key(
        "organizations_deleted_by_fkey",
        "organizations",
        "users",
        ["deleted_by"],
        ["id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    op.drop_constraint(
        "organizations_deleted_by_fkey", "organizations", type_="foreignkey"
    )
    op.drop_index("ix_users_id", table_name="users")
    op.drop_table("users")

"""add organizations table

Revision ID: 491f803b2c79
Revises:
Create Date: 2026-12-09 11:32:05.534526

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "491f803b2c79"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "organizations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("key", sa.String(), unique=True),
        sa.Column("name", sa.String()),
        sa.Column("logo_url", sa.String()),
        sa.Column("deleted_at", sa.DateTime(timezone=True)),
        # FK to users is added in 0002, once users exists
        sa.Column("deleted_by", sa.Integer()),
    )


def downgrade() -> None:
    op.drop_table("organizations")

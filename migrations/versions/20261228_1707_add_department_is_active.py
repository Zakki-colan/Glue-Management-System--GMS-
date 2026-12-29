"""Add is_active to departments.

Revision ID: 20261228_department_active
Revises: 20261228_initial
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261228_department_active"
down_revision: str | None = "20261228_initial"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "departments",
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
    )


def downgrade() -> None:
    op.drop_column("departments", "is_active")

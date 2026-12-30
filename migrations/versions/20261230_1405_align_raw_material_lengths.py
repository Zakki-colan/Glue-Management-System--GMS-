"""Align raw material columns with request limits."""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261230_raw_material_lengths"
down_revision: str | None = "20261230_raw_material_unit_cost"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.alter_column(
        "raw_material", "material_code",
        existing_type=sa.String(length=30), type_=sa.String(length=35),
        existing_nullable=False,
    )
    op.alter_column(
        "raw_material", "category",
        existing_type=sa.String(length=70), type_=sa.String(length=100),
        existing_nullable=False,
    )
    op.alter_column(
        "raw_material", "unit",
        existing_type=sa.String(length=50), type_=sa.String(length=60),
        existing_nullable=False,
    )
    op.alter_column(
        "raw_material", "storage_location",
        existing_type=sa.String(length=20), type_=sa.String(length=100),
        existing_nullable=False, nullable=True,
    )


def downgrade() -> None:
    op.alter_column(
        "raw_material", "storage_location",
        existing_type=sa.String(length=100), type_=sa.String(length=20),
        existing_nullable=True, nullable=False,
    )
    op.alter_column(
        "raw_material", "unit",
        existing_type=sa.String(length=60), type_=sa.String(length=50),
        existing_nullable=False,
    )
    op.alter_column(
        "raw_material", "category",
        existing_type=sa.String(length=100), type_=sa.String(length=70),
        existing_nullable=False,
    )
    op.alter_column(
        "raw_material", "material_code",
        existing_type=sa.String(length=35), type_=sa.String(length=30),
        existing_nullable=False,
    )

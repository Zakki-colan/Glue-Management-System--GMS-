"""Create raw material inventory table."""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261230_raw_material"
down_revision: str | None = "20261230_refresh_tokens"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "raw_material",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("material_code", sa.String(length=30), nullable=False),
        sa.Column("material_name", sa.String(length=100), nullable=False),
        sa.Column("category", sa.String(length=70), nullable=False),
        sa.Column("unit", sa.String(length=50), nullable=False),
        sa.Column("current_stock", sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column("minimum_stock", sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column("unit_stock", sa.Numeric(precision=12, scale=2), nullable=False),
        sa.Column("storage_location", sa.String(length=20), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("material_code"),
    )
    op.create_index(op.f("ix_raw_material_id"), "raw_material", ["id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_raw_material_id"), table_name="raw_material")
    op.drop_table("raw_material")

"""Add unit cost to raw materials."""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261230_raw_material_unit_cost"
down_revision: str | None = "20261230_raw_material"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "raw_material",
        sa.Column(
            "unit_cost",
            sa.Numeric(precision=12, scale=2),
            server_default=sa.text("0"),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_column("raw_material", "unit_cost")

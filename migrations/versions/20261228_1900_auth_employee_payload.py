"""Add designations and registration fields.

Revision ID: 20261228_auth_payload
Revises: 20261228_users
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261228_auth_payload"
down_revision: str | None = "20261228_users"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "designations",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("designation_name", sa.String(length=100), nullable=False),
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
        sa.UniqueConstraint("designation_name"),
    )
    op.create_index(op.f("ix_designations_id"), "designations", ["id"], unique=False)
    op.execute(
        sa.text(
            "INSERT INTO designations (designation_name) "
            "SELECT 'Default' WHERE NOT EXISTS "
            "(SELECT 1 FROM designations WHERE designation_name = 'Default')"
        )
    )
    op.add_column("employees", sa.Column("designation_id", sa.Integer(), nullable=True))
    op.create_foreign_key(
        "fk_employees_designation_id",
        "employees",
        "designations",
        ["designation_id"],
        ["id"],
    )
    op.add_column(
        "users",
        sa.Column("role_id", sa.Integer(), nullable=False, server_default=sa.text("3")),
    )


def downgrade() -> None:
    op.drop_column("users", "role_id")
    op.drop_constraint("fk_employees_designation_id", "employees", type_="foreignkey")
    op.drop_column("employees", "designation_id")
    op.drop_index(op.f("ix_designations_id"), table_name="designations")
    op.drop_table("designations")

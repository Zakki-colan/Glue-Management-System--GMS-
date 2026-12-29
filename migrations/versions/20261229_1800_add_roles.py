"""Create roles table and link users to roles.

Revision ID: 20261229_roles
Revises: 20261229_designation_fields
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261229_roles"
down_revision: str | None = "20261229_designation_fields"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "roles",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("role_name", sa.String(length=80), nullable=False),
        sa.Column("description", sa.String(length=240), nullable=True),
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False,
        ),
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
        sa.UniqueConstraint("role_name"),
    )
    op.create_index(op.f("ix_roles_id"), "roles", ["id"], unique=False)
    op.bulk_insert(
        sa.table(
            "roles",
            sa.column("id", sa.Integer()),
            sa.column("role_name", sa.String()),
            sa.column("description", sa.String()),
        ),
        [
            {"id": 1, "role_name": "ADMIN", "description": "Administrator"},
            {"id": 2, "role_name": "MANAGER", "description": "Manager"},
            {"id": 3, "role_name": "EMPLOYEE", "description": "Employee"},
            {
                "id": 4,
                "role_name": "SUPER_ADMIN",
                "description": "Super administrator",
            },
        ],
    )
    op.create_foreign_key(
        "fk_users_role_id",
        "users",
        "roles",
        ["role_id"],
        ["id"],
        ondelete="RESTRICT",
    )


def downgrade() -> None:
    op.drop_constraint("fk_users_role_id", "users", type_="foreignkey")
    op.drop_index(op.f("ix_roles_id"), table_name="roles")
    op.drop_table("roles")

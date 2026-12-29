"""Add role_id to employees and remove the legacy user role string."""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261229_employee_role_id"
down_revision: str | None = "20261229_roles"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("employees", sa.Column("role_id", sa.Integer(), nullable=True))
    op.execute("UPDATE employees SET role_id = 3 WHERE role_id IS NULL")
    op.alter_column("employees", "role_id", nullable=False)
    op.create_index(op.f("ix_employees_role_id"), "employees", ["role_id"])
    op.create_foreign_key(
        "fk_employees_role_id", "employees", "roles", ["role_id"], ["id"],
        ondelete="RESTRICT",
    )

    op.execute(
        "UPDATE users SET role_id = CASE LOWER(role) "
        "WHEN 'admin' THEN 1 WHEN 'manager' THEN 2 "
        "WHEN 'employee' THEN 3 WHEN 'super_admin' THEN 4 "
        "ELSE role_id END"
    )
    op.drop_column("users", "role")


def downgrade() -> None:
    op.add_column("users", sa.Column("role", sa.String(length=20), nullable=True))
    op.execute(
        "UPDATE users SET role = roles.role_name "
        "FROM roles WHERE users.role_id = roles.id"
    )
    op.alter_column("users", "role", nullable=False)
    op.drop_constraint("fk_employees_role_id", "employees", type_="foreignkey")
    op.drop_index(op.f("ix_employees_role_id"), table_name="employees")
    op.drop_column("employees", "role_id")

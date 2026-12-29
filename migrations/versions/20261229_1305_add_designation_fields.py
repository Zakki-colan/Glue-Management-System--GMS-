"""Add designation description, department, and active fields.

Revision ID: 20261229_designation_fields
Revises: 20261228_auth_payload
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "20261229_designation_fields"
down_revision: Union[str, None] = "20261228_auth_payload"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "designations",
        sa.Column("description", sa.Text(), nullable=True),
    )
    op.add_column(
        "designations",
        sa.Column("department_id", sa.Integer(), nullable=True),
    )
    op.add_column(
        "designations",
        sa.Column(
            "is_active",
            sa.Boolean(),
            server_default=sa.text("true"),
            nullable=False,
        ),
    )
    op.create_foreign_key(
        "fk_designations_department_id",
        "designations",
        "departments",
        ["department_id"],
        ["id"],
    )

    op.execute(
        sa.text(
            "UPDATE designations "
            "SET department_id = (SELECT MIN(id) FROM departments) "
            "WHERE department_id IS NULL"
        )
    )
    op.execute(
        sa.text(
            """
            DO $$
            BEGIN
                IF NOT EXISTS (
                    SELECT 1 FROM designations WHERE department_id IS NULL
                ) THEN
                    ALTER TABLE designations
                    ALTER COLUMN department_id SET NOT NULL;
                END IF;
            END $$;
            """
        )
    )


def downgrade() -> None:
    op.drop_constraint(
        "fk_designations_department_id",
        "designations",
        type_="foreignkey",
    )
    op.drop_column("designations", "is_active")
    op.drop_column("designations", "department_id")
    op.drop_column("designations", "description")

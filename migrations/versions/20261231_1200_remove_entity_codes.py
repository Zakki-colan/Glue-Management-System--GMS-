"""Remove employee, product, raw material, and supplier code columns.

Revision ID: 20261231_remove_entity_codes
Revises: 60a003919348
"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "20261231_remove_entity_codes"
down_revision: str | None = "60a003919348"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.drop_constraint("employees_employee_code_key", "employees", type_="unique")
    op.drop_column("employees", "employee_code")
    op.drop_constraint("products_product_code_key", "products", type_="unique")
    op.drop_column("products", "product_code")
    op.drop_constraint("raw_material_material_code_key", "raw_material", type_="unique")
    op.drop_column("raw_material", "material_code")
    op.drop_constraint("suppliers_supplier_code_key", "suppliers", type_="unique")
    op.drop_column("suppliers", "supplier_code")


def downgrade() -> None:
    op.add_column("employees", sa.Column("employee_code", sa.String(length=35), nullable=True))
    op.add_column("products", sa.Column("product_code", sa.String(length=35), nullable=True))
    op.add_column("raw_material", sa.Column("material_code", sa.String(length=30), nullable=True))
    op.add_column("suppliers", sa.Column("supplier_code", sa.String(length=35), nullable=True))
    op.execute("UPDATE employees SET employee_code = 'EMP-' || id::text")
    op.execute("UPDATE products SET product_code = 'PRD-' || id::text")
    op.execute("UPDATE raw_material SET material_code = 'MAT-' || id::text")
    op.execute("UPDATE suppliers SET supplier_code = 'SUP-' || id::text")
    op.alter_column("employees", "employee_code", nullable=False)
    op.alter_column("products", "product_code", nullable=False)
    op.alter_column("raw_material", "material_code", nullable=False)
    op.alter_column("suppliers", "supplier_code", nullable=False)
    op.create_unique_constraint("employees_employee_code_key", "employees", ["employee_code"])
    op.create_unique_constraint("products_product_code_key", "products", ["product_code"])
    op.create_unique_constraint("raw_material_material_code_key", "raw_material", ["material_code"])
    op.create_unique_constraint("suppliers_supplier_code_key", "suppliers", ["supplier_code"])

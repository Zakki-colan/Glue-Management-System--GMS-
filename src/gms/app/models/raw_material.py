from typing import TYPE_CHECKING
from decimal import Decimal

if TYPE_CHECKING:
    from gms.app.models.supplier import SupplierMaterial
from sqlalchemy import String, Boolean, Text, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from gms.app.models.base import Base, TimestampMixin
from gms.app.common.validation import clean_optional_text, clean_text, positive_int, strict_bool


class RawMaterial(Base, TimestampMixin):
    __tablename__ = "raw_material"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    material_code: Mapped[str] = mapped_column(String(35), unique=True, nullable=False)
    material_name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)
    unit: Mapped[str] = mapped_column(String(60), nullable=False)
    current_stock: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0"), nullable=False)
    minimum_stock: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0"), nullable=False)
    unit_stock: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0"), nullable=False)
    unit_cost: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0"), nullable=False)
    storage_location: Mapped[str | None] = mapped_column(String(100), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    supplier_links: Mapped[list["SupplierMaterial"]] = relationship("SupplierMaterial", back_populates="raw_material", cascade="all, delete-orphan")
    
    @validates("id")
    def validate_id(self, _key, value):
        return positive_int(value, "id", nullable=True)

    @validates("material_code")
    def validate_material_code(self, _key, value):
        return clean_text(
            value,
            "material_code",
            max_length=35,
            uppercase=True)

    @validates("material_name", "category", "unit")
    def validate_text_fields(self, key, value):
        return clean_text(value, key)

    @validates("storage_location", "description")
    def validate_optional_fields(self, key, value):
        return clean_optional_text(value, key)

    @validates("current_stock", "minimum_stock", "unit_cost")
    def validate_amounts(self, key, value):
        amount = Decimal(str(value))

        if amount < 0:
            raise ValueError(f"{key} cannot be negative")
        return amount

    @validates("is_active")
    def validate_is_active(self, _key, value):
        return strict_bool(value, "is_active")

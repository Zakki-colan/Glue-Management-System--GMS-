from decimal import Decimal
from sqlalchemy import Boolean, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, validates
from gms.app.common.validation import clean_optional_text, clean_text, positive_int, strict_bool
from gms.app.models.base import Base, TimestampMixin

class Product(Base, TimestampMixin):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    product_code: Mapped[str] = mapped_column(String(35), unique=True, nullable=False)
    product_name: Mapped[str] = mapped_column(String(120), nullable=False)
    category: Mapped[str] = mapped_column(String(80), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    packaging_size: Mapped[Decimal] = mapped_column(Numeric(10, 3), nullable=False)
    packaging_unit: Mapped[str] = mapped_column(String(20), nullable=False)
    selling_price: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0"), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    @validates("id")
    def validate_id(self, _key, value):
        return positive_int(value, "id", nullable=True)

    @validates("product_code")
    def validate_product_code(self, _key, value):
        return clean_text(value, "product_code", max_length=35, uppercase=True)

    @validates("product_name", "category", "packaging_unit")
    def validate_text_fields(self, key, value):
        return clean_text(value, key)

    @validates("description")
    def validate_description(self, _key, value):
        return clean_optional_text(value, "description")

    @validates("packaging_size", "selling_price")
    def validate_amounts(self, key, value):
        amount = Decimal(str(value))

        if key == "packaging_size" and amount <= 0:
            raise ValueError("packaging_size must be greater than zero")

        if key == "selling_price" and amount < 0:
            raise ValueError("selling_price cannot be negative")
        return amount

    @validates("is_active")
    def validate_is_active(self, _key, value):
        return strict_bool(value, "is_active")
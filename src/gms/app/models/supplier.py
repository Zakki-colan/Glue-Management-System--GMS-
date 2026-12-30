from sqlalchemy import String, Integer, Boolean, CheckConstraint, ForeignKey, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from decimal import Decimal
from gms.app.models.raw_material import RawMaterial
from gms.app.models.base import Base, TimestampMixin
from gms.app.common.validation import strict_bool, clean_text, clean_optional_text


class Supplier(Base, TimestampMixin):
    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    supplier_code: Mapped[str] = mapped_column(String(35), unique=True, nullable=False)
    supplier_name: Mapped[str] = mapped_column(String(120), nullable=False)
    contact_person: Mapped[str | None] = mapped_column(String(100), nullable=True)
    email: Mapped[str | None] = mapped_column(String(120), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    address: Mapped[str | None] = mapped_column(Text, nullable=True)
    city: Mapped[str | None] = mapped_column(String(80), nullable=True)
    state: Mapped[str | None] = mapped_column(String(80), nullable=True)
    country: Mapped[str | None] = mapped_column(String(80), nullable=True)
    payment_terms: Mapped[str | None] = mapped_column(String(120), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    material_links: Mapped[list["SupplierMaterial"]] = relationship("SupplierMaterial",back_populates="supplier",cascade="all, delete-orphan")

    @validates("supplier_code")
    def validate_supplier_code(self, key, value):
        return clean_text(value, "Supplier code", max_length=35, uppercase=True)

    @validates("supplier_name")
    def validate_supplier_name(self, key, value):
        return clean_text(value, "Supplier name", max_length=120)

    @validates("contact_person")
    def validate_contact_person(self, key, value):
        return clean_optional_text(value, "Contact person", max_length=100)

    @validates("email")
    def validate_email(self, key, value):
        value = clean_optional_text(value, "Email", max_length=120)
        if value and "@" not in value:
            raise ValueError("Enter a valid email address")
        return value.lower() if value else None

    @validates("phone")
    def validate_phone(self, key, value):
        return clean_optional_text(value, "Phone", max_length=20)

    @validates("address")
    def validate_address(self, key, value):
        return clean_optional_text(value, "Address")

    @validates("city")
    def validate_city(self, key, value):
        return clean_optional_text(value, "City", max_length=80)

    @validates("state")
    def validate_state(self, key, value):
        return clean_optional_text(value, "State", max_length=80)

    @validates("country")
    def validate_country(self, key, value):
        return clean_optional_text(value, "Country", max_length=80)

    @validates("payment_terms")
    def validate_payment_terms(self, key, value):
        return clean_optional_text(value, "Payment terms", max_length=120)

    @validates("is_active")
    def validate_is_active(self, key, value):
        return strict_bool(value, "Active status")


class SupplierMaterial(Base, TimestampMixin):
    __tablename__ = "supplier_materials"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    supplier_id: Mapped[int] = mapped_column(ForeignKey("suppliers.id", ondelete="CASCADE"),nullable=False)
    raw_material_id: Mapped[int] = mapped_column(ForeignKey("raw_material.id", ondelete="CASCADE"), nullable=False)
    supplier_material_code: Mapped[str | None] = mapped_column(String(50), nullable=True)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0.00"), nullable=False)
    lead_time_days: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_preferred: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    supplier: Mapped["Supplier"] = relationship("Supplier", back_populates="material_links")
    raw_material: Mapped["RawMaterial"] = relationship("RawMaterial", back_populates="supplier_links")
    
    
    @validates("supplier_material_code")
    def validate_supplier_material_code(self, key, value):
        return clean_optional_text(value, "Supplier material code", max_length=50)

    @validates("unit_price")
    def validate_unit_price(self, key, value):
        value = Decimal(str(value))
        if value < 0:
            raise ValueError("Unit price cannot be negative")
        return value

    @validates("lead_time_days")
    def validate_lead_time_days(self, key, value):
        if type(value) is not int or value < 0:
            raise ValueError("Lead time must be zero or a positive number")
        return value

    @validates("is_preferred")
    def validate_is_preferred(self, key, value):
        return strict_bool(value, "Preferred status")
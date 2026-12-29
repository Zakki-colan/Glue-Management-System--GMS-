from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates

from gms.app.common.validation import (
    clean_optional_text,
    clean_text,
    positive_int,
    strict_bool,
)
from gms.app.models.base import Base, TimestampMixin


class Department(Base, TimestampMixin):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    department_name: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)

    employees = relationship("Employee", back_populates="department")
    designations = relationship("Designation", back_populates="department")

    @validates("id")
    def validate_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "id", nullable=True)

    @validates("department_name")
    def validate_department_name(self, _key: str, value: str) -> str:
        return clean_text(value, "department_name", max_length=100)

    @validates("description")
    def validate_description(self, _key: str, value: str | None) -> str | None:
        return clean_optional_text(value, "description")

    @validates("is_active")
    def validate_is_active(self, _key: str, value: bool) -> bool:
        return strict_bool(value, "is_active")

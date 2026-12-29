from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from gms.app.common.validation import  clean_optional_text, clean_text, positive_int, strict_bool
from gms.app.models.base import Base, TimestampMixin


class Designation(Base, TimestampMixin):
    __tablename__ = "designations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    designation_name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"))
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)

    department = relationship("Department", back_populates="designations")
    employees = relationship("Employee", back_populates="designation")

    @validates("id")
    def validate_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "id", nullable=True)

    @validates("designation_name")
    def validate_designation_name(self, _key: str, value: str) -> str:
        return clean_text(value, "designation_name", max_length=100)

    @validates("description")
    def validate_description(self, _key: str, value: str | None) -> str | None:
        return clean_optional_text(value, "description")

    @validates("department_id")
    def validate_department_id(self, _key: str, value: int) -> int:
        department_id = positive_int(value, "department_id")
        assert department_id is not None
        return department_id

    @validates("is_active")
    def validate_is_active(self, _key: str, value: bool) -> bool:
        return strict_bool(value, "is_active")

from datetime import date
from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from gms.app.common.validation import  clean_text, positive_int, strict_bool, valid_email, valid_hire_date, valid_phone
from gms.app.models.base import Base, TimestampMixin


class Employee(Base, TimestampMixin):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    employee_code: Mapped[str] = mapped_column(String(35), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(String(80), nullable=False)
    last_name: Mapped[str] = mapped_column(String(80), nullable=False)
    email: Mapped[str] = mapped_column(String(130), unique=True, nullable=False)
    phone: Mapped[str | None] = mapped_column(String(15), unique=True, nullable=True)
    hire_date: Mapped[date] = mapped_column(Date, nullable=False)
    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    department_id: Mapped[int] = mapped_column( ForeignKey("departments.id"), nullable=False)
    designation_id: Mapped[int | None] = mapped_column(ForeignKey("designations.id"), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)

    department = relationship("Department", back_populates="employees")
    designation = relationship("Designation", back_populates="employees")
    role = relationship("Role", back_populates="employees")

    @validates("id")
    def validate_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "id", nullable=True)

    @validates("employee_code")
    def validate_employee_code(self, _key: str, value: str) -> str:
        return clean_text(value, "employee_code", max_length=35, uppercase=True)

    @validates("first_name", "last_name")
    def validate_name(self, key: str, value: str) -> str:
        return clean_text(value, key, max_length=80)

    @validates("email")
    def validate_email(self, _key: str, value: str) -> str:
        return valid_email(value)

    @validates("phone")
    def validate_phone(self, _key: str, value: str | None) -> str | None:
        return valid_phone(value)

    @validates("hire_date")
    def validate_hire_date(self, _key: str, value: date) -> date:
        return valid_hire_date(value)

    @validates("department_id")
    def validate_department_id(self, _key: str, value: int) -> int:
        department_id = positive_int(value, "department_id")
        if department_id is None:
            raise ValueError("department_id cannot be None")
        return department_id

    @validates("designation_id")
    def validate_designation_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "designation_id", nullable=True)

    @validates("is_active")
    def validate_is_active(self, _key: str, value: bool) -> bool:
        return strict_bool(value, "is_active")

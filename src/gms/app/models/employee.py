from datetime import date
from sqlalchemy import String, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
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
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id"), nullable=False)
    designation_id: Mapped[int | None] = mapped_column(ForeignKey("designations.id"), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    
    department = relationship("Department", back_populates="employees")
    designation = relationship("Designation", back_populates="employees")
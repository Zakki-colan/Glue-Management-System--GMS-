from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from gms.app.models.base import Base, TimestampMixin

class Department(Base, TimestampMixin):
    __tablename__ = "departments"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    department_name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    
    employees = relationship("Employee", back_populates="department")
    designations = relationship( "Designation", back_populates="department")
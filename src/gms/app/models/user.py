from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column
from gms.app.models.base import Base, TimestampMixin

class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False)
    role_id: Mapped[int] = mapped_column(nullable=False, default=3)
    employee_id: Mapped[int | None] = mapped_column(ForeignKey("employees.id"),nullable=True,)
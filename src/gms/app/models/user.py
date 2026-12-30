from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from gms.app.common.validation import clean_text, positive_int
from gms.app.models.base import Base, TimestampMixin
if TYPE_CHECKING:
    from gms.app.models.role import Role


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(70), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(240), nullable=False)
    role_id: Mapped[int] = mapped_column( ForeignKey("roles.id", ondelete="RESTRICT"), nullable=False, index=True)
    employee_id: Mapped[int | None] = mapped_column(ForeignKey("employees.id"), unique=True, nullable=True )

    role: Mapped[Role] = relationship("Role", back_populates="users")
    refresh_tokens = relationship(
        "RefreshToken", back_populates="user", cascade="all, delete-orphan"
    )

    @validates("id")
    def validate_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "id", nullable=True)

    @validates("username")
    def validate_username(self, _key: str, value: str) -> str:
        return clean_text(value, "username", min_length=2, max_length=70)

    @validates("password_hash")
    def validate_password_hash(self, _key: str, value: str) -> str:
        if type(value) is not str or not value:
            raise ValueError("password_hash must be a non-empty string")
        if len(value) > 240:
            raise ValueError("password_hash cannot exceed 240 characters")
        return value

    @validates("role_id")
    def validate_role_id(self, _key: str, value: int) -> int:
        result = positive_int(value, "role_id")
        if result is None:
            raise ValueError("role_id must be a positive integer")
        return result

    @validates("employee_id")
    def validate_employee_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "employee_id", nullable=True)

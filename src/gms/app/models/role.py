from typing import TYPE_CHECKING
from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from gms.app.common.validation import clean_optional_text, clean_text, positive_int, strict_bool
from gms.app.models.base import Base, TimestampMixin

if TYPE_CHECKING:
    from gms.app.models.employee import Employee
    from gms.app.models.user import User


class Role(Base, TimestampMixin):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    role_name: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(String(240), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    users: Mapped[list[User]] = relationship("User", back_populates="role")
    employees: Mapped[list["Employee"]] = relationship("Employee", back_populates="role")

    @validates("id")
    def validate_id(self, _key: str, value: int | None) -> int | None:
        return positive_int(value, "id", nullable=True)

    @validates("role_name")
    def validate_role_name(self, _key: str, value: str) -> str:
        return clean_text(
            value, "role_name", min_length=3, max_length=80, uppercase=True
        )

    @validates("description")
    def validate_description(self, _key: str, value: str | None) -> str | None:
        return clean_optional_text(value, "description", max_length=240)

    @validates("is_active")
    def validate_is_active(self, _key: str, value: bool) -> bool:
        return strict_bool(value, "is_active")

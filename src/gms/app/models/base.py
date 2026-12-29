from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, validates


class Base(DeclarativeBase):
    pass


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    @validates("created_at", "updated_at")
    def validate_timestamp(self, key: str, value: datetime | None) -> datetime | None:
        if value is None:
            return value
        if type(value) is not datetime:
            raise ValueError(f"{key} must be a datetime or None")
        return value

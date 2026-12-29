import re
from datetime import date, datetime


def clean_text(
    value: str,
    field: str,
    *,
    min_length: int = 1,
    max_length: int | None = None,
    uppercase: bool = False,
) -> str:
    if type(value) is not str:
        raise ValueError(f"{field} must be a string")

    value = value.strip()
    if uppercase:
        value = value.upper()

    if len(value) < min_length:
        raise ValueError(f"{field} must contain at least {min_length} characters")
    if max_length is not None and len(value) > max_length:
        raise ValueError(f"{field} cannot exceed {max_length} characters")
    return value


def clean_optional_text(
    value: str | None, field: str, *, max_length: int | None = None
) -> str | None:
    if value is None:
        return None
    if type(value) is not str:
        raise ValueError(f"{field} must be a string or None")

    value = value.strip()
    if max_length is not None and len(value) > max_length:
        raise ValueError(f"{field} cannot exceed {max_length} characters")
    return value or None


def positive_int(
    value: int | None, field: str, *, nullable: bool = False
) -> int | None:
    if value is None and nullable:
        return None
    if type(value) is not int or value <= 0:
        raise ValueError(
            f"{field} must be a positive integer" + (" or None" if nullable else "")
        )
    return value


def strict_bool(value: bool, field: str) -> bool:
    if type(value) is not bool:
        raise ValueError(f"{field} must be a boolean")
    return value


def valid_email(value: str) -> str:
    value = clean_text(value, "email", max_length=130).lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
        raise ValueError("email must be a valid email address")
    return value


def valid_phone(value: str | None) -> str | None:
    if value is None:
        return None
    if type(value) is not str:
        raise ValueError("phone must be a string or None")
    value = value.strip()
    if not re.fullmatch(r"\+?[0-9]{7,15}", value):
        raise ValueError("phone must contain 7 to 15 digits and may start with +")
    return value


def valid_hire_date(value: date) -> date:
    if type(value) is not date or isinstance(value, datetime):
        raise ValueError("hire_date must be a date")
    if value > date.today():
        raise ValueError("hire_date cannot be in the future")
    return value

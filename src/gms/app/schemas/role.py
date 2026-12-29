from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field,  field_validator
from gms.app.common.validation import clean_optional_text, clean_text
from gms.app.common.response import APIResponse


def normalize_role_name(value: str | None) -> str | None:
    if value is None:
        return value
    return clean_text(value, "role_name", min_length=3, max_length=80, uppercase=True)


def normalize_description(value: str | None) -> str | None:
    if value is None:
        return value
    return clean_optional_text(value, "description", max_length=240)


class RoleCreate(BaseModel):
    role_name: str = Field(min_length=3, max_length=80)
    description: str | None = Field(default=None, max_length=240)

    @field_validator("role_name")
    @classmethod
    def validate_role_name(cls, value: str) -> str:
        normalized = normalize_role_name(value) or ""
        if not 3 <= len(normalized) <= 80:
            raise ValueError("role_name must contain 3 to 80 characters")
        return normalized

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        return normalize_description(value)


class RoleUpdate(BaseModel):
    role_name: str | None = Field(default=None, min_length=3, max_length=80)
    description: str | None = Field(default=None, max_length=240)
    is_active: bool | None = None

    @field_validator("role_name")
    @classmethod
    def validate_role_name(cls, value: str | None) -> str | None:
        normalized = normalize_role_name(value)
        if normalized is not None and not 3 <= len(normalized) <= 80:
            raise ValueError("role_name must contain 3 to 80 characters")
        return normalized

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        return normalize_description(value)


class RoleResponse(BaseModel):
    id: int
    role_name: str
    description: str | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


RoleCreateResponse = APIResponse[RoleResponse | None]
RoleListResponse = APIResponse[list[RoleResponse] | None]

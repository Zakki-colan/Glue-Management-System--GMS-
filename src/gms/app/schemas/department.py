from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, StrictStr, field_validator

from gms.app.common.pagination import PaginatedResponse
from gms.app.common.response import APIResponse
from gms.app.common.validation import clean_optional_text, clean_text


class DepartmentCreate(BaseModel):
    department_name: StrictStr = Field(min_length=1, max_length=100)
    description: StrictStr | None = None

    @field_validator("department_name")
    @classmethod
    def validate_department_name(cls, value: str) -> str:
        return clean_text(value, "department_name", max_length=100)

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        return clean_optional_text(value, "description")


class DepartmentUpdate(BaseModel):
    department_name: StrictStr | None = Field(
        default=None, min_length=1, max_length=100
    )
    description: StrictStr | None = None

    @field_validator("department_name")
    @classmethod
    def validate_department_name(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return clean_text(value, "department_name", max_length=100)

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        return clean_optional_text(value, "description")


class DepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    department_name: str
    description: str | None
    is_active: bool
    created_at: datetime


PaginatedDepartmentResponse = PaginatedResponse[DepartmentResponse]

DepartmentCreateResponse = APIResponse[DepartmentResponse]
DepartmentListResponse = APIResponse[PaginatedDepartmentResponse]
DepartmentDeleteResponse = APIResponse[DepartmentResponse | None]

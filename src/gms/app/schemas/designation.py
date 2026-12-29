from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr, field_validator

from gms.app.common.pagination import PaginatedResponse
from gms.app.common.response import APIResponse
from gms.app.common.validation import clean_optional_text, clean_text


class DesignationDepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    name: str = Field(
        validation_alias="department_name",
        serialization_alias="name",
    )


class DesignationCreate(BaseModel):
    designation_name: StrictStr = Field(min_length=1, max_length=100)
    description: StrictStr | None = None
    departmant_id: StrictInt = Field(gt=0)

    @field_validator("designation_name")
    @classmethod
    def validate_designation_name(cls, value: str) -> str:
        return clean_text(value, "designation_name", max_length=100)

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        return clean_optional_text(value, "description")


class DesignationUpdate(BaseModel):
    designation_name: StrictStr | None = Field(
        default=None, min_length=1, max_length=100
    )
    description: StrictStr | None = None
    departmant_id: StrictInt | None = Field(default=None, gt=0)

    @field_validator("designation_name")
    @classmethod
    def validate_designation_name(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return clean_text(value, "designation_name", max_length=100)

    @field_validator("description")
    @classmethod
    def validate_description(cls, value: str | None) -> str | None:
        return clean_optional_text(value, "description")


class DesignationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    designation_name: str
    description: str | None
    department: DesignationDepartmentResponse
    is_active: bool
    created_at: datetime


PaginatedDesignationResponse = PaginatedResponse[DesignationResponse]
DesignationCreateResponse = APIResponse[DesignationResponse]
DesignationListResponse = APIResponse[PaginatedDesignationResponse]
DesignationDeleteResponse = APIResponse[DesignationResponse | None]

from datetime import date
from pydantic import BaseModel, ConfigDict, Field, field_validator
from gms.app.common.pagination import PaginatedResponse
from gms.app.common.response import APIResponse
from gms.app.common.validation import (
    clean_text,
    valid_email,
    valid_hire_date,
    valid_phone,
)


class EmployeeDepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    name: str = Field(
        validation_alias="department_name",
        serialization_alias="name",
    )


class EmployeeCreate(BaseModel):
    employee_code: str = Field(min_length=1, max_length=35)
    first_name: str = Field(min_length=1, max_length=80)
    last_name: str = Field(min_length=1, max_length=80)
    email: str = Field(max_length=130)
    phone: str | None = Field(default=None, pattern=r"\+?[0-9]{7,15}")
    hire_date: date
    department_id: int = Field(gt=0)
    designation_id: int = Field(gt=0)
    password: str = Field(min_length=4, max_length=50)
    role_id: int = Field(gt=0)

    @field_validator("employee_code")
    @classmethod
    def validate_employee_code(cls, value: str) -> str:
        return clean_text(value, "employee_code", max_length=35, uppercase=True)

    @field_validator("first_name", "last_name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        return clean_text(value, "name", max_length=80)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        return valid_email(value)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        return valid_phone(value)

    @field_validator("hire_date")
    @classmethod
    def validate_hire_date(cls, value: date) -> date:
        return valid_hire_date(value)


class EmployeeUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=80)
    last_name: str | None = Field(default=None, min_length=1, max_length=80)
    email: str | None = Field(default=None, max_length=130)
    phone: str | None = Field(default=None, pattern=r"\+?[0-9]{7,15}")
    hire_date: date | None = None
    department_id: int | None = Field(default=None, gt=0)
    designation_id: int | None = Field(default=None, gt=0)
    role_id: int | None = Field(default=None ,gt=0)

    @field_validator("first_name", "last_name")
    @classmethod
    def validate_name(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return clean_text(value, "name", max_length=80)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return valid_email(value)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        return valid_phone(value)

    @field_validator("hire_date")
    @classmethod
    def validate_hire_date(cls, value: date | None) -> date | None:
        return valid_hire_date(value) if value is not None else None


class EmployeeSelfUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: str | None = Field(default=None, min_length=1, max_length=80)
    last_name: str | None = Field(default=None, min_length=1, max_length=80)
    email: str | None = Field(default=None, max_length=130)
    phone: str | None = Field(default=None, pattern=r"\+?[0-9]{7,15}")

    @field_validator("first_name", "last_name")
    @classmethod
    def validate_name(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return clean_text(value, "name", max_length=80)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return valid_email(value)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: str | None) -> str | None:
        return valid_phone(value)


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    employee_code: str
    first_name: str
    last_name: str
    email: str
    phone: str | None
    hire_date: date
    department: EmployeeDepartmentResponse
    designation_id: int | None
    role_id: int
    is_active: bool


PaginatedEmployeeResponse = PaginatedResponse[EmployeeResponse]

EmployeeCreateResponse = APIResponse[EmployeeResponse]
EmployeeListResponse = APIResponse[PaginatedEmployeeResponse]
EmployeeDeleteResponse = APIResponse[EmployeeResponse | None]
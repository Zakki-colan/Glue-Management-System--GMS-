from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from gms.app.common.pagination import PaginatedResponse
from gms.app.common.response import APIResponse


class EmployeeDepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    name: str = Field(
        validation_alias="department_name",
        serialization_alias="name",
    )


class EmployeeCreate(BaseModel):
    employee_code: str
    first_name: str
    last_name: str
    email: str
    phone: str | None = None
    hire_date: date
    department_id: int
    designation_id: int
    password: str
    role_id: int


class EmployeeUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    hire_date: date | None = None
    department_id: int | None = None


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
    is_active: bool


PaginatedEmployeeResponse = PaginatedResponse[EmployeeResponse]

EmployeeCreateResponse = APIResponse[EmployeeResponse]
EmployeeListResponse = APIResponse[PaginatedEmployeeResponse]
EmployeeDeleteResponse = APIResponse[EmployeeResponse | None]
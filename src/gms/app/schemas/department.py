from datetime import datetime

from pydantic import BaseModel, ConfigDict

from gms.app.common.pagination import PaginatedResponse
from gms.app.common.response import APIResponse


class DepartmentCreate(BaseModel):
    department_name: str
    description: str | None = None


class DepartmentUpdate(BaseModel):
    department_name: str | None = None
    description: str | None = None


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
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from gms.app.common.pagination import PaginatedResponse
from gms.app.common.response import APIResponse

class DesignationDepartmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    name: str = Field(
        validation_alias="department_name",
        serialization_alias="name",
    )

class DesignationCreate(BaseModel):
    
    designation_name: str
    description: str | None = None
    departmant_id: int
    
class DesignationUpdate(BaseModel):
    
    designation_name: str | None = None
    description: str | None = None
    departmant_id: int | None = None
    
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
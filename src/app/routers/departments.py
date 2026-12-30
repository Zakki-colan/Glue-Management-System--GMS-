from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.common.pagination import PaginationParams, pagination_params
from app.dependencies.auth import require_roles
from app.dependencies.database import get_db
import app.permissions as permissions
from app.models.user import User
from app.schemas.department import DepartmentCreate, DepartmentCreateResponse, DepartmentDeleteResponse, DepartmentListResponse, DepartmentUpdate

DEPARTMENT_ADMIN_ROLES = getattr(permissions, "DEPARTMENT_ADMIN_ROLES", ())
DEPARTMENT_MANAGE_ROLES = permissions.DEPARTMENT_MANAGE_ROLES

from app.services.department import activate_department, create_department, deactivate_department, get_all_departments, get_department, update_department

router = APIRouter(prefix="/departments", tags=["Department's"])


@router.post("/", status_code=201, response_model=DepartmentCreateResponse)
def create_department_route(
    department: DepartmentCreate, db: Session = Depends(get_db),
    user: User = Depends(require_roles(*DEPARTMENT_MANAGE_ROLES)),):

    return create_department(db, department)


@router.get("/", response_model=DepartmentListResponse)
def list_departments( pagination: PaginationParams = Depends(pagination_params), db: Session = Depends(get_db),):
    return get_all_departments(db, pagination)


@router.get("/{department_id}", response_model=DepartmentCreateResponse)
def get_department_route( department_id: int, db: Session = Depends(get_db)):

    return get_department(db, department_id)


@router.put("/{department_id}", response_model=DepartmentCreateResponse)
def update_department_route( department_id: int, department: DepartmentUpdate,
    db: Session = Depends(get_db), user: User = Depends(require_roles(*DEPARTMENT_MANAGE_ROLES)),):

    return update_department(db, department_id, department_data=department)


@router.delete("/{department_id}", response_model=DepartmentDeleteResponse)
def deactivate_department_route( department_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles(*DEPARTMENT_ADMIN_ROLES))):

    return deactivate_department(db, department_id)


@router.put("/{department_id}/activate", response_model=DepartmentCreateResponse)
def activate_department_route( department_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles(*DEPARTMENT_ADMIN_ROLES))):

    return activate_department(db, department_id)
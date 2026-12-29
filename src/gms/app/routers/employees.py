from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from gms.app.common.pagination import PaginationParams, pagination_params
from gms.app.dependencies.auth import require_roles
from gms.app.dependencies.database import get_db
from gms.app.models.user import User
from gms.app.schemas.employee import (
    EmployeeCreate,
    EmployeeCreateResponse,
    EmployeeDeleteResponse,
    EmployeeListResponse,
    EmployeeUpdate,
)
from gms.app.services.employee import (
    activate_employee,
    create_employee,
    deactivate_employee,
    get_all_employee,
    get_employee,
    update_employee,
)

router = APIRouter(prefix="/employees", tags=["employees"])


@router.post("/", response_model=EmployeeCreateResponse, status_code=201)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    _user: User = Depends(require_roles("admin", "manager")),
):
    
    return create_employee(db, employee)

@router.get("/", response_model=EmployeeListResponse)
def list_employees(
    pagination: PaginationParams = Depends(pagination_params),
    db: Session = Depends(get_db),
    _user: User = Depends(require_roles("admin", "manager")),
):
    return get_all_employee(db, pagination)


@router.get("/me", response_model=EmployeeCreateResponse)
def own_employee_profile(
    db: Session = Depends(get_db),
    user: User = Depends(require_roles("admin", "manager", "employee")),
):
    if user.employee_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No employee profile is linked to this account",
        )
    return get_employee(db, user.employee_id)


@router.get("/{employee_id}", response_model=EmployeeCreateResponse)
def employee_detail(
    employee_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles("admin", "manager", "employee")),
):
    if user.role == "employee" and user.employee_id != employee_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Employees can only view their own profile",
        )
    
    return get_employee(db, employee_id)

@router.put("/{employee_id}", response_model=EmployeeCreateResponse)
def edit_employee(
    employee_id: int,
    employee_date: EmployeeUpdate,
    db: Session = Depends(get_db),
    _user: User = Depends(require_roles("admin", "manager")),
):
    return update_employee(db, employee_id, employee_date)

@router.delete("/{employee_id}", response_model=EmployeeDeleteResponse)
def remove_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(require_roles("admin")),
):
    return deactivate_employee(db, employee_id)


@router.put("/{employee_id}/activate", response_model=EmployeeCreateResponse)
def activate_employee_route(
    employee_id: int,
    db: Session = Depends(get_db),
    _user: User = Depends(require_roles("admin")),
):
    return activate_employee(db, employee_id)
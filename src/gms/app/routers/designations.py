from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from gms.app.common.pagination import PaginationParams, pagination_params
from gms.app.dependencies.auth import require_roles
from gms.app.dependencies.database import get_db
from gms.app.permissions import (
    DESIGNATION_ADMIN_ROLES,
    DESIGNATION_MANAGE_ROLES,
)
from gms.app.models.user import User
from gms.app.schemas.designation import (
    DesignationCreate,
    DesignationCreateResponse,
    DesignationDeleteResponse,
    DesignationListResponse,
    DesignationUpdate,
)
from gms.app.services.designation import (
    activate_designation,
    create_designation,
    deactivate_designation,
    get_all_designations,
    get_designation,
    update_designation,
)

router = APIRouter(prefix="/designation", tags=["Designation"])


@router.post("/", status_code=201, response_model=DesignationCreateResponse)
def create_designation_route( designation: DesignationCreate, db: Session = Depends(get_db), user: User = Depends(require_roles(*DESIGNATION_MANAGE_ROLES)),):
    return create_designation(db, designation)


@router.get("/", response_model=DesignationListResponse)
def list_designation( pagnation: PaginationParams = Depends(pagination_params), db: Session = Depends(get_db)):
    return get_all_designations(db, pagnation)


@router.get("/{designation_id}", response_model=DesignationCreateResponse)
def get_designation_route(designation_id: int, db: Session = Depends(get_db)):
    return get_designation(db, designation_id)


@router.put("/{designation_id}", response_model=DesignationCreateResponse)
def update_designation_route( designation_id: int, designation: DesignationUpdate, db: Session = Depends(get_db), user: User = Depends(require_roles(*DESIGNATION_MANAGE_ROLES)),):
    return update_designation(db, designation_id, designation_data=designation)


@router.delete("/{designation_id}", response_model=DesignationDeleteResponse)
def deactivate_designation_route( designation_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles(*DESIGNATION_ADMIN_ROLES)),):
    return deactivate_designation(db, designation_id)


@router.put("/{designation_id}/activate", response_model=DesignationCreateResponse)
def activate_designation_route( designation_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles(*DESIGNATION_ADMIN_ROLES)),):
    return activate_designation(db, designation_id)
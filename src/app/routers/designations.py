from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.common.pagination import PaginationParams, pagination_params
from app.dependencies.auth import require_roles
from app.dependencies.database import get_db
import app.permissions as permissions
from app.models.user import User
from app.schemas.designation import DesignationCreate, DesignationCreateResponse, DesignationDeleteResponse, DesignationListResponse, DesignationUpdate
from app.services.designation import activate_designation, create_designation, deactivate_designation, get_all_designations, get_designation, update_designation

DESIGNATION_MANAGE_ROLES = getattr(permissions, "DESIGNATION_MANAGE_ROLES", ("admin",))

router = APIRouter(prefix="/designation", tags=["Designation's"])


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
def deactivate_designation_route( designation_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles(*DESIGNATION_MANAGE_ROLES)),):
    return deactivate_designation(db, designation_id)


@router.put("/{designation_id}/activate", response_model=DesignationCreateResponse)
def activate_designation_route( designation_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles(*DESIGNATION_MANAGE_ROLES)),):
    return activate_designation(db, designation_id)
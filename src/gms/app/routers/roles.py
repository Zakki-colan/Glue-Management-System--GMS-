from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from gms.app.dependencies.auth import get_current_user, require_roles
from gms.app.dependencies.database import get_db
from gms.app.schemas.role import RoleCreate, RoleUpdate
from gms.app.services.role import (
    create_role,
    deactivate_role,
    get_all_roles,
    get_role_by_id,
    update_role,
)

router = APIRouter(prefix="/roles", tags=["Role Management"])


@router.post("/")
def create_new_role(
    data: RoleCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("SUPER_ADMIN")),
):
    return create_role(db, data)


@router.get("/")
def get_roles(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return get_all_roles(db)


@router.get("/{role_id}")
def get_role(
    role_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    return get_role_by_id(db, role_id)


@router.put("/{role_id}")
def update_existing_role(
    role_id: int,
    data: RoleUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("SUPER_ADMIN")),
):
    return update_role(db, role_id, data)


@router.patch("/{role_id}/deactivate")
def deactivate_existing_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_roles("SUPER_ADMIN")),
):
    return deactivate_role(db, role_id)

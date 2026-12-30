from fastapi import APIRouter, Depends
from gms.app.common.response import APIResponse
from sqlalchemy.orm import Session
from gms.app.common.pagination import PaginationParams, PaginatedResponse, pagination_params
from gms.app.dependencies.auth import require_roles
from gms.app.dependencies.database import get_db
from gms.app.models.user import User
from gms.app.schemas.raw_material import RawMaterialCreate, RawMaterialResponse, RawMaterialUpdate
from gms.app.services.raw_material import activate_raw_material, create_raw_material, deactivate_raw_material, get_all_raw_materials, get_low_stock_materials, get_raw_material, update_raw_material

RawMaterialListResponse = APIResponse[PaginatedResponse[RawMaterialResponse]]
RawMaterialItemResponse = APIResponse[RawMaterialResponse]

router = APIRouter(prefix="/raw-materials", tags=["Raw Material Management"])

@router.post("/", response_model=RawMaterialItemResponse,status_code=201)

def add_raw_material(data: RawMaterialCreate, db: Session = Depends(get_db), user: User = Depends(require_roles("admin", "manager"))):
    return create_raw_material(db, data)

@router.get("/",response_model=RawMaterialListResponse)

def list_raw_materials(pagination: PaginationParams = Depends(pagination_params),db: Session = Depends(get_db)):
    return get_all_raw_materials(db, pagination)

@router.get("/low-stock",response_model=RawMaterialListResponse)

def list_low_stock_materials(pagination: PaginationParams = Depends(pagination_params),db: Session = Depends(get_db)):
    return get_low_stock_materials(db, pagination)

@router.get("/{material_id}", response_model=RawMaterialItemResponse)

def get_raw_material_route(material_id: int, db: Session = Depends(get_db)):
    return get_raw_material(db, material_id)

@router.put("/{material_id}", response_model=RawMaterialItemResponse)

def edit_raw_material(
    material_id: int, data: RawMaterialUpdate, db: Session = Depends(get_db),
    user: User = Depends(require_roles("admin", "manager"))):
    return update_raw_material(db, material_id, data)

@router.delete("/{material_id}", response_model=RawMaterialItemResponse)

def remove_raw_material(material_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles("admin"))):
    return deactivate_raw_material(db, material_id)

@router.put("/{material_id}/activate", response_model=RawMaterialItemResponse)

def activate_raw_material_route(material_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles("admin"))):
    return activate_raw_material(db, material_id)
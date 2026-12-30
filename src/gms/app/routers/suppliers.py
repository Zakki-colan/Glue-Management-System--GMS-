from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from gms.app.dependencies.database import get_db
from gms.app.dependencies.auth import require_roles
from gms.app.common.pagination import pagination_params
from gms.app.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierCreateResponse, SupplierListResponse, SupplierDeleteResponse, SupplierMaterialCreate, SupplierMaterialResponseBody, SupplierMaterialListResponse
from gms.app.services.supplier import create_supplier, get_supplier, get_all_suppliers, update_supplier, deactivate_supplier, activate_supplier, add_material_to_supplier, get_supplier_materials, remove_material_from_supplier

router = APIRouter(prefix="/supplier", tags=["Supplier Management"])

@router.post("/", response_model=SupplierCreateResponse, status_code=201)

def create_supplier_route(supplier_data: SupplierCreate, db: Session = Depends(get_db), current_user=Depends(require_roles("admin", "manager"))):
    return create_supplier(db, supplier_data)


@router.get("/", response_model=SupplierListResponse)

def get_all_suppliers_route(pagination=Depends(pagination_params), db: Session = Depends(get_db), current_user=Depends(require_roles("admin", "manager"))):
    return get_all_suppliers(db, pagination)


@router.get("/{supplier_id}", response_model=SupplierCreateResponse)

def get_supplier_route(supplier_id: int, db: Session = Depends(get_db), current_user=Depends(require_roles("admin", "manager"))):
    return get_supplier(db, supplier_id)


@router.put("/{supplier_id}", response_model=SupplierCreateResponse)

def update_supplier_route(supplier_id: int, supplier_data: SupplierUpdate, db: Session = Depends(get_db), current_user=Depends(require_roles("admin", "manager"))):
    return update_supplier(db, supplier_id, supplier_data)


@router.delete("/{supplier_id}", response_model=SupplierDeleteResponse)

def deactivate_supplier_route(supplier_id: int, db: Session = Depends(get_db), current_user=Depends(require_roles("admin"))):
    return deactivate_supplier(db, supplier_id)


@router.put("/{supplier_id}/activate", response_model=SupplierCreateResponse)

def activate_supplier_route(
    supplier_id: int, db: Session = Depends(get_db), current_user=Depends(require_roles("admin"))):
    return activate_supplier(db, supplier_id)


@router.post( "/{supplier_id}/materials", response_model=SupplierMaterialResponseBody, status_code=201)

def add_material_route( supplier_id: int, material_data: SupplierMaterialCreate, db: Session = Depends(get_db), current_user=Depends(require_roles("admin", "manager"))):
    return add_material_to_supplier(db, supplier_id, material_data)

@router.get("/{supplier_id}/materials", response_model=SupplierMaterialListResponse)

def get_supplier_materials_route(supplier_id: int, db: Session = Depends(get_db), current_user=Depends(require_roles("admin", "manager"))):
    return get_supplier_materials(db, supplier_id)

@router.delete("/{supplier_id}/materials/{raw_material_id}")

def remove_material_route( supplier_id: int, raw_material_id: int, db: Session = Depends(get_db), current_user=Depends(require_roles("admin"))):
    return remove_material_from_supplier(db, supplier_id, raw_material_id)
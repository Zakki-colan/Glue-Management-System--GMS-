from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from gms.app.models.supplier import Supplier, SupplierMaterial
from gms.app.models.raw_material import RawMaterial
from gms.app.schemas.supplier import SupplierCreate, SupplierUpdate
from gms.app.common.pagination import PaginatedResponse, PaginationParams, paginated_response, pagination_params, paginate_query
from gms.app.common.response import success_response

def create_supplier(db: Session, supplier_data: SupplierCreate):
    
    existing_supplier = db.query(Supplier).filter(
        Supplier.supplier_code == supplier_data.supplier_code
    ).first()
    
    if existing_supplier:
        raise HTTPException(status_code=409, detail="Supplier code is already exists")
    
    supplier = Supplier(**supplier_data.model_dump())
    
    try:
        db.add(supplier)
        db.commit()
        db.refresh(supplier)
        return success_response(message="Supplier created successfully", data=supplier, status_code=201)
    
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Supplier code already exists")
    
def get_supplier(db: Session, supplier_id: int):
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_active == True,
    ).first()

    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")

    return success_response(message="Supplier retrieved successfully", data=supplier)


def get_all_suppliers(db: Session, pagination: PaginationParams):
    query = db.query(Supplier).filter(
        Supplier.is_active == True
    ).order_by(Supplier.id)

    suppliers, total = paginate_query(query, pagination)
    data = paginated_response(suppliers, total, pagination)
    return success_response(message="Suppliers retrieved successfully", data=data)

def update_supplier(db: Session, supplier_id: int, supplier_data: SupplierUpdate):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_active == True,
    ).first()

    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")

    update_data = supplier_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(status_code=400, detail="Please provide at least one field to update")

    for field, value in update_data.items():
        setattr(supplier, field, value)

    try:
        db.commit()
        db.refresh(supplier)
        return success_response(message="Supplier updated successfully", data=supplier)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="Unable to update supplier because of a data conflict")

def deactivate_supplier(db: Session, supplier_id: int):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_active == True,
    ).first()

    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")

    supplier.is_active = False
    db.commit()

    return success_response(message="Supplier deactivated successfully", data=None)

def activate_supplier(db: Session, supplier_id: int):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_active == False,
    ).first()

    if not supplier:
        raise HTTPException(status_code=404, detail="Inactive supplier not found")

    supplier.is_active = True
    db.commit()
    db.refresh(supplier)

    return success_response(message="Supplier activated successfully", data=supplier)

def add_material_to_supplier(db: Session, supplier_id: int, material_data):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_active == True,
    ).first()

    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")

    material = db.query(RawMaterial).filter(
        RawMaterial.id == material_data.raw_material_id,
        RawMaterial.is_active == True,
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Raw material not found")

    existing_link = db.query(SupplierMaterial).filter(
        SupplierMaterial.supplier_id == supplier_id,
        SupplierMaterial.raw_material_id == material_data.raw_material_id,
    ).first()

    if existing_link:
        raise HTTPException(status_code=409, detail="This raw material is already linked to the supplier")

    supplier_material = SupplierMaterial(supplier_id=supplier_id, **material_data.model_dump())

    try:
        db.add(supplier_material)
        db.commit()
        db.refresh(supplier_material)

        return success_response(message="Raw material linked to supplier successfully", data=supplier_material, status_code=201)
    
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="Supplier and raw material are already linked")

def get_supplier_materials(db: Session, supplier_id: int):
    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id,
        Supplier.is_active == True,
    ).first()

    if not supplier:
        raise HTTPException(status_code=404, detail="Supplier not found")

    materials = db.query(SupplierMaterial).filter(
        SupplierMaterial.supplier_id == supplier_id
    ).all()

    return success_response( message="Supplier materials retrieved successfully", data=materials)

def remove_material_from_supplier(db: Session, supplier_id: int, raw_material_id: int):
    supplier_material = db.query(SupplierMaterial).filter(
        SupplierMaterial.supplier_id == supplier_id,
        SupplierMaterial.raw_material_id == raw_material_id,
    ).first()

    if not supplier_material:
        raise HTTPException(status_code=404, detail="Supplier material link not found")

    db.delete(supplier_material)
    db.commit()

    return success_response(message="Raw material removed from supplier successfully", data=None)

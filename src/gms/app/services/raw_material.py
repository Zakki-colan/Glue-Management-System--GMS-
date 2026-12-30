from fastapi import HTTPException
from sqlalchemy.orm import Session
from gms.app.common.pagination import PaginationParams, paginate_query, paginated_response
from gms.app.common.response import success_response
from gms.app.models.raw_material import RawMaterial
from gms.app.schemas.raw_material import RawMaterialCreate, RawMaterialUpdate


def create_raw_material(db: Session, data: RawMaterialCreate):
    existing_material = db.query(RawMaterial).filter(
        RawMaterial.material_code == data.material_code
    ).first()

    if existing_material:
        raise HTTPException(status_code=409, detail="Raw material code already exists")

    new_material = RawMaterial(
        material_code=data.material_code,
        material_name=data.material_name,
        category=data.category,
        unit=data.unit,
        current_stock=data.opening_stock,
        minimum_stock=data.minimum_stock,
        unit_cost=data.unit_cost,
        storage_location=data.storage_location,
        description=data.description
)
    db.add(new_material)

    try:
        db.commit()
        db.refresh(new_material)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409,detail="Unable to create raw material because of duplicate or invalid data")

    return success_response(message="Raw material created successfully",data=new_material,status_code=201)

def get_raw_material(db: Session, material_id: int):
    material = db.query(RawMaterial).filter(
        RawMaterial.id == material_id,
        RawMaterial.is_active.is_(True)
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Raw material not found")

    return success_response(message="Raw material retrieved successfully",data=material)


def get_all_raw_materials(db: Session, pagination: PaginationParams):
    query = (db.query(RawMaterial).filter(RawMaterial.is_active.is_(True)).order_by(RawMaterial.id))

    materials, total = paginate_query(query, pagination)
    result = paginated_response( materials, total, pagination)

    return success_response(message="Raw materials retrieved successfully", data=result)

def update_raw_material(db: Session,material_id: int,data: RawMaterialUpdate):

    material = db.query(RawMaterial).filter(
        RawMaterial.id == material_id,
        RawMaterial.is_active.is_(True)
    ).first()

    if not material:
        raise HTTPException(status_code=404,detail="Raw material not found")

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(material, field, value)

    try:
        db.commit()
        db.refresh(material)
    except Exception:
        db.rollback()
        raise HTTPException( status_code=400, detail="Unable to update raw material")

    return success_response(message="Raw material updated successfully", data=material)

def deactivate_raw_material(db: Session, material_id: int):

    material = db.query(RawMaterial).filter(
        RawMaterial.id == material_id,
        RawMaterial.is_active.is_(True)
    ).first()

    if not material:
        raise HTTPException(status_code=404,detail="Raw material not found")

    material.is_active = False
    db.commit()
    db.refresh(material)

    return success_response(message="Raw material deactivated successfully", data=material)

def activate_raw_material(db: Session, material_id: int):
    material = db.query(RawMaterial).filter(
        RawMaterial.id == material_id
    ).first()

    if not material:
        raise HTTPException(status_code=404, detail="Raw material not found")

    if material.is_active:
        raise HTTPException( status_code=400, detail="Raw material is already active")
    material.is_active = True

    db.commit()
    db.refresh(material)

    return success_response( message="Raw material activated successfully", data=material)

def get_low_stock_materials( db: Session, pagination: PaginationParams):
    query = (
        db.query(RawMaterial).filter(
            RawMaterial.is_active.is_(True),
            RawMaterial.current_stock <= RawMaterial.minimum_stock
        ).order_by(RawMaterial.id))

    materials, total = paginate_query(query, pagination)
    result = paginated_response( materials, total, pagination)
    
    return success_response(message="Low stock raw materials retrieved successfully", data=result)
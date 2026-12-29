from fastapi import HTTPException
from sqlalchemy.orm import Session

from gms.app.common.pagination import (
    PaginationParams,
    paginate_query,
    paginated_response,
)
from gms.app.common.response import success_response
from gms.app.models.department import Department
from gms.app.models.designation import Designation
from gms.app.schemas.designation import DesignationCreate, DesignationUpdate


def create_designation(db: Session, designation: DesignationCreate):

    department = (
        db.query(Department)
        .filter(
            Department.id == designation.departmant_id, Department.is_active == True
        )
        .first()
    )

    if not department:
        raise HTTPException(status_code=404, detail="Department Not Found")

    existing_designation = (
        db.query(Designation)
        .filter(
            Designation.designation_name == designation.designation_name,
            Designation.department_id == designation.departmant_id,
        )
        .first()
    )

    if existing_designation:
        raise HTTPException(
            status_code=400, detail="Designation already exists in this department"
        )

    new_designation = Designation(
        designation_name=designation.designation_name,
        description=designation.description,
        department_id=designation.departmant_id,
    )

    db.add(new_designation)
    db.commit()
    db.refresh(new_designation)

    return success_response(
        message="Designation created successfully",
        data=new_designation,
        status_code=201,
    )


def get_designation(db: Session, designation_id: int):

    designation = (
        db.query(Designation)
        .filter(Designation.id == designation_id, Designation.is_active == True)
        .first()
    )

    if not designation:
        raise HTTPException(status_code=404, detail="Designation Not Found")

    return success_response(
        message="Designation retrieved successfully", data=designation, status_code=200
    )


def get_all_designations(db: Session, pagination: PaginationParams):

    query = (
        db.query(Designation)
        .filter(Designation.is_active == True)
        .order_by(Designation.id)
    )

    designations, total = paginate_query(query, pagination)

    result = paginated_response(designations, total, pagination)

    return success_response(
        message="Designation retrieved successfully", data=result, status_code=200
    )


def update_designation(
    db: Session, designation_id: int, designation_data: DesignationUpdate
):

    designation = (
        db.query(Designation)
        .filter(Designation.id == designation_id, Designation.is_active == True)
        .first()
    )

    if not designation:
        raise HTTPException(status_code=404, detail="Designation Not Found")

    update_data = designation_data.model_dump(exclude_unset=True)

    new_name = update_data.get("department_id", designation.designation_name)

    new_department_id = update_data.get("department_id", designation.department_id)

    department = (
        db.query(Department)
        .filter(Department.id == new_department_id, Department.is_active == True)
        .first()
    )

    if not department:
        raise HTTPException(status_code=404, detail="Department Not Found")

    existing_designation = (
        db.query(Designation)
        .filter(
            Designation.designation_name == new_name,
            Designation.department_id == new_department_id,
            Designation.id != designation_id,
        )
        .first()
    )

    if existing_designation:
        raise HTTPException(
            status_code=400, detail="Designation already exists in this department"
        )

    for key, value in update_data.items():
        setattr(designation, key, value)

    db.commit()
    db.refresh(designation)

    return success_response(
        message="Designation updated successfully", data=designation, status_code=200
    )


def deactivate_designation(db: Session, designation_id: int):

    designation = (
        db.query(Designation)
        .filter(Designation.id == designation_id, Designation.is_active == True)
        .first()
    )

    if not designation:
        raise HTTPException(status_code=404, detail="Designation Not Found")
    designation.is_active = False

    db.commit()
    db.refresh(designation)

    return success_response(
        message="Designation deactivated successfully", data=None, status_code=200
    )


def activate_designation(db: Session, designation_id: int):

    designation = db.query(Designation).filter(Designation.id == designation_id).first()

    if not designation:
        raise HTTPException(status_code=404, detail="Designation Not Found")

    if designation.is_active:
        raise HTTPException(status_code=400, detail="Designation is already active")

    department = (
        db.query(Department)
        .filter(
            Department.id == designation.department_id, Department.is_active == True
        )
        .first()
    )

    if not department:
        raise HTTPException(
            status_code=400,
            detail="Cannot activate designation because its department is inactive",
        )

    designation.is_active = True

    db.commit()
    db.refresh(designation)

    return success_response(
        message="Designation activated successfully", data=designation, status_code=200
    )

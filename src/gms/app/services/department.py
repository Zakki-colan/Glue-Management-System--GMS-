from fastapi import HTTPException
from sqlalchemy.orm import Session

from gms.app.common.pagination import (
    PaginationParams,
    paginate_query,
    paginated_response,
)
from gms.app.common.response import success_response
from gms.app.models.department import Department
from gms.app.schemas.department import DepartmentCreate, DepartmentUpdate


def create_department(db: Session, department: DepartmentCreate):
    existing_department = (
        db.query(Department)
        .filter(Department.department_name == department.department_name)
        .first()
    )

    if existing_department:
        raise HTTPException(status_code=400, detail="Department already exists")

    new_department = Department(
        department_name=department.department_name, description=department.description
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return success_response(
        message="Department created Successfully", data=new_department, status_code=201
    )


def get_department(db: Session, department_id: int):

    department = (
        db.query(Department)
        .filter(Department.id == department_id, Department.is_active == True)
        .first()
    )

    if not department:
        raise HTTPException(status_code=404, detail=" Department Not Found")

    return success_response(
        message="Department Retrived Successfully", data=department, status_code=200
    )


def get_all_departments(db: Session, pagination: PaginationParams):
    query = (
        db.query(Department)
        .filter(Department.is_active == True)
        .order_by(Department.id)
    )

    departments, total = paginate_query(query, pagination)

    result = paginated_response(departments, total, pagination)

    return success_response(
        message="Department Retrived Successfully", data=result, status_code=200
    )


def update_department(
    db: Session, department_id: int, department_data: DepartmentUpdate
):
    department = (
        db.query(Department)
        .filter(Department.id == department_id, Department.is_active == True)
        .first()
    )

    if not department:
        raise HTTPException(status_code=404, detail="Department Not Found")

    update_data = department_data.model_dump(exclude_unset=True)

    if "department_name" in update_data:
        existing_department = (
            db.query(Department)
            .filter(
                Department.department_name == update_data["department_name"],
                Department.id != department_id,
            )
            .first()
        )

        if existing_department:
            raise HTTPException(
                status_code=400, detail="Department name is already exists"
            )

        for key, value in update_data.items():
            setattr(department, key, value)

        db.commit()
        db.refresh(department)

    return success_response(
        message="Department Update Successfully", data=department, status_code=200
    )


def deactivate_department(db: Session, department_id: int):
    department = (
        db.query(Department)
        .filter(Department.id == department_id, Department.is_active == True)
        .first()
    )

    if not department:
        raise HTTPException(status_code=404, detail="Department Not Found")

    department.is_active = False

    db.commit()

    return success_response(
        message="Department deactivated successfully", data=None, status_code=200
    )


def activate_department(db: Session, department_id: int):
    department = db.query(Department).filter(Department.id == department_id).first()

    if not department:
        raise HTTPException(status_code=404, detail="Department Not Found")

    department.is_active = True
    db.commit()
    db.refresh(department)

    return success_response(
        message="Department activated successfully", data=department, status_code=200
    )

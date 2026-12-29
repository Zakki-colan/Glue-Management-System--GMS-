from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from gms.app.common.pagination import (
    PaginationParams,
    paginate_query,
    paginated_response,
)
from gms.app.common.response import success_response
from gms.app.dependencies.auth import hash_password
from gms.app.models.department import Department
from gms.app.models.designation import Designation
from gms.app.models.employee import Employee
from gms.app.models.role import Role
from gms.app.models.user import User
from gms.app.schemas.employee import EmployeeCreate, EmployeeUpdate

def create_employee(db: Session, employee: EmployeeCreate):
    role = db.query(Role).filter(
        Role.id == employee.role_id, Role.is_active.is_(True)
    ).first()
    if role is None:
        raise HTTPException(status_code=400, detail="Invalid or inactive role_id")

    existing_email = db.query(Employee).filter(Employee.email == employee.email).first()
    if existing_email:
        raise HTTPException(status_code=409, detail="Employee email already exists")

    existing_code = (
        db.query(Employee)
        .filter(Employee.employee_code == employee.employee_code)
        .first()
    )
    if existing_code:
        raise HTTPException(status_code=409, detail="Employee code already exists")

    if employee.phone:
        existing_phone = (
            db.query(Employee).filter(Employee.phone == employee.phone).first()
        )
        if existing_phone:
            raise HTTPException(status_code=409, detail="Phone number already exists")

    department = (
        db.query(Department).filter(Department.id == employee.department_id).first()
    )

    if not department:
        raise HTTPException(status_code=404, detail="Department Not Found")

    designation = (
        db.query(Designation).filter(Designation.id == employee.designation_id).first()
    )
    if not designation:
        raise HTTPException(status_code=404, detail="Designation Not Found")

    new_employee = Employee(
        employee_code=employee.employee_code,
        first_name=employee.first_name,
        last_name=employee.last_name,
        email=employee.email,
        phone=employee.phone,
        hire_date=employee.hire_date,
        role_id=role.id,
        department_id=employee.department_id,
        designation_id=employee.designation_id,
    )

    db.add(new_employee)
    db.flush()

    user = User(
        username=employee.email,
        password_hash=hash_password(employee.password),
        role=role,
        role_id=employee.role_id,
        employee_id=new_employee.id,
    )
    db.add(user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Employee or user already exists")

    db.refresh(new_employee)

    return success_response(message="Employee created Successfully", data=new_employee)


def get_employee(db: Session, employee_id: int):

    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id, Employee.is_active == True)
        .first()
    )

    if not employee:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    return success_response(
        message="Employee retrieved successfully", data=employee, status_code=200
    )


def get_all_employee(db: Session, pagination: PaginationParams):
    query = db.query(Employee).filter(Employee.is_active == True).order_by(Employee.id)
    employees, total = paginate_query(query, pagination)
    result = paginated_response(employees, total, pagination)

    return success_response(
        message="Employees retrieved successfully", data=result, status_code=200
    )


def update_employee(db: Session, employee_id: int, employee_date: EmployeeUpdate):
    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id, Employee.is_active == True)
        .first()
    )

    if not employee:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    update_data = employee_date.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing_email = (
            db.query(Employee)
            .filter(Employee.email == update_data["email"], Employee.id != employee_id)
            .first()
        )

        if existing_email:
            raise HTTPException(status_code=400, detail="Email already exists")

    if update_data.get("phone"):
        existing_phone = (
            db.query(Employee)
            .filter(Employee.phone == update_data["phone"], Employee.id != employee_id)
            .first()
        )

        if existing_phone:
            raise HTTPException(status_code=400, detail="Phone number already exists")

    if "department_id" in update_data:
        department = (
            db.query(Department)
            .filter(Department.id == update_data["department_id"])
            .first()
        )

        if not department:
            raise HTTPException(status_code=404, detail="Department not found")

    if "designation_id" in update_data and update_data["designation_id"] is not None:
        designation = (
            db.query(Designation)
            .filter(Designation.id == update_data["designation_id"])
            .first()
        )

        if not designation:
            raise HTTPException(status_code=404, detail="Designation Not Found")

    if "role_id" in update_data:
        role = db.query(Role).filter(
            Role.id == update_data["role_id"], Role.is_active.is_(True)
        ).first()
        if not role:
            raise HTTPException(status_code=400, detail="Invalid or inactive role_id")

    for field, value in update_data.items():
        setattr(employee, field, value)

    if "role_id" in update_data:
        linked_user = db.query(User).filter(User.employee_id == employee_id).first()
        if linked_user:
            linked_user.role_id = update_data["role_id"]

    db.commit()
    db.refresh(employee)

    return success_response(message="Employee retrieved successfully", data=employee)


def deactivate_employee(db: Session, employee_id: int):
    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id, Employee.is_active == True)
        .first()
    )

    if not employee:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    employee.is_active = False
    db.commit()
    db.refresh(employee)

    return success_response(message="Employee is successfullu Deactive", data=employee)


def activate_employee(db: Session, employee_id: int):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if not employee:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    employee.is_active = True
    db.commit()
    db.refresh(employee)

    return success_response(
        message="Employee activated successfully", data=employee, status_code=200
    )

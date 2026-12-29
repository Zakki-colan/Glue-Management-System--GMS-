from sqlalchemy.orm import Session

from gms.app.common.response import error_response, success_response
from gms.app.models.role import Role
from gms.app.schemas.role import RoleCreate, RoleUpdate


def create_role(db: Session, data: RoleCreate):

    existing_role = db.query(Role).filter(Role.role_name.ilike(data.role_name)).first()

    if existing_role:
        return error_response(message="Role already exists", status_code=409)

    role = Role(role_name=data.role_name.strip().upper(), description=data.description)

    db.add(role)
    db.commit()
    db.refresh(role)

    return success_response(
        message="Role created successfully", data=role, status_code=201
    )


def get_all_roles(db: Session):

    roles = db.query(Role).order_by(Role.id).all()
    return success_response(message="Roles fetched successfully", data=roles)


def get_role_by_id(db: Session, role_id: int):

    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        return error_response(message="Role not found", status_code=404)

    return success_response(message="Role fetched successfully", data=role)


def update_role(db: Session, role_id: int, data: RoleUpdate):

    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        return error_response(message="Role not found", status_code=404)

    update_data = data.model_dump(exclude_unset=True)

    if update_data.get("role_name"):
        new_name = update_data["role_name"].strip().upper()

        existing_role = (
            db.query(Role)
            .filter(Role.role_name.ilike(new_name), Role.id != role_id)
            .first()
        )

        if existing_role:
            return error_response(message="Role name already exists", status_code=409)

        update_data["role_name"] = new_name

    for key, value in update_data.items():
        setattr(role, key, value)

    db.commit()
    db.refresh(role)

    return success_response(message="Role updated successfully", data=role)


def deactivate_role(db: Session, role_id: int):

    role = db.query(Role).filter(Role.id == role_id).first()

    if not role:
        return error_response(message="Role not found", status_code=404)

    if not role.is_active:
        return error_response(message="Role is already inactive", status_code=400)

    if db.query(Role).filter(Role.id == role_id, Role.users.any()).first():
        return error_response(
            message="Cannot deactivate a role assigned to users", status_code=409
        )

    role.is_active = False

    db.commit()
    db.refresh(role)

    return success_response(message="Role deactivated successfully", data=role)

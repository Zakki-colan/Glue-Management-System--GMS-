from gms.app.permissions.role_permissions import (
    ADMIN,
    DEPARTMENT_ADMIN_ROLES,
    DEPARTMENT_MANAGE_ROLES,
    DESIGNATION_ADMIN_ROLES,
    DESIGNATION_MANAGE_ROLES,
    EMPLOYEE,
    EMPLOYEE_ADMIN_ROLES,
    EMPLOYEE_MANAGE_ROLES,
    EMPLOYEE_VIEW_ROLES,
    MANAGER,
    ROLE_CREATE_ROLES,
    ROLE_UPDATE_ROLES,
    SUPER_ADMIN,
)
from gms.app.permissions.dependencies import (
    get_current_admin,
    get_current_employee,
    get_current_super_admin,
)

__all__ = [
    "ADMIN",
    "DEPARTMENT_ADMIN_ROLES",
    "DEPARTMENT_MANAGE_ROLES",
    "DESIGNATION_ADMIN_ROLES",
    "DESIGNATION_MANAGE_ROLES",
    "EMPLOYEE",
    "EMPLOYEE_ADMIN_ROLES",
    "EMPLOYEE_MANAGE_ROLES",
    "EMPLOYEE_VIEW_ROLES",
    "MANAGER",
    "ROLE_CREATE_ROLES",
    "ROLE_UPDATE_ROLES",
    "SUPER_ADMIN",
    "get_current_admin",
    "get_current_employee",
    "get_current_super_admin",
]

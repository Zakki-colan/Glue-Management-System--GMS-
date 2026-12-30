from gms.app.dependencies.auth import require_roles

get_current_admin = require_roles("ADMIN", "SUPER_ADMIN", "MANAGER")
get_current_super_admin = require_roles("SUPER_ADMIN")
get_current_employee = require_roles("EMPLOYEE")

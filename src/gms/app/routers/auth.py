from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from gms.app.common.response import success_response
from gms.app.dependencies.auth import create_access_token, verify_password
from gms.app.dependencies.database import get_db
from gms.app.models.employee import Employee
from gms.app.models.user import User
from gms.app.schemas.auth import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login")
def login(data: dict, db: Session = Depends(get_db),):
    login_request = LoginRequest.model_validate(data)
    query = db.query(User).join(Employee, Employee.id == User.employee_id)
    query = query.filter(Employee.email.ilike(login_request.email))

    user = next(
        (
            candidate
            for candidate in query.all()
            if verify_password(login_request.password, candidate.password_hash)
        ),
        None,
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = TokenResponse(
        role=user.role.role_name,
        access_token=create_access_token(user),
    )
    return success_response(
        message="Login successful",
        data=token.model_dump(),
    )
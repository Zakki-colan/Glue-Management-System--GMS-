import hashlib
import secrets
from datetime import UTC, datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, or_
from sqlalchemy.orm import Session
from gms.app.common.response import success_response
from gms.app.dependencies.auth import (
    create_access_token,
    hash_password,
    verify_password,
)
from gms.app.dependencies.database import get_db
from gms.app.models.employee import Employee
from gms.app.models.refresh_token import RefreshToken
from gms.app.models.role import Role
from gms.app.models.user import User
from gms.app.permissions.dependencies import (
    get_current_admin,
    get_current_super_admin,
)
from gms.app.schemas.auth import (
    LoginRequest,
    LogoutRequest,
    RefreshTokenRequest,
    RegisterRequest,
    RoleUpdateRequest,
)
from gms.app.config.settings import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])


def _create_refresh_token() -> str:
    return secrets.token_urlsafe(48)


def _hash_refresh_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _refresh_token_expiry() -> datetime:
    return datetime.now(UTC) + timedelta(
        days=settings.REFRESH_TOKEN_EXPIRE_DAYS
    )


def _save_refresh_token(user_id: int, token: str, db: Session) -> None:
    db.add(
        RefreshToken(
            user_id=user_id,
            token_hash=_hash_refresh_token(token),
            expires_at=_refresh_token_expiry(),
        )
    )
    db.flush()


def _generate_token_pair(user: User, db: Session) -> dict:
    refresh_token = _create_refresh_token()
    _save_refresh_token(user.id, refresh_token, db)
    return {
        "access_token": create_access_token(user),
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


def _user_data(user: User) -> dict:
    return {
        "id": user.id,
        "username": user.username,
        "role": user.role.role_name,
        "employee_id": user.employee_id,
    }


@router.post("/login")
def login(data: dict, db: Session = Depends(get_db),):
    login_request = LoginRequest.model_validate(data)
    identifier = login_request.email.strip().casefold()
    query = db.query(User).outerjoin(Employee, Employee.id == User.employee_id)
    query = query.filter(
        or_(
            func.lower(User.username) == identifier,
            func.lower(Employee.email) == identifier,
        )
    )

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
    if not user.role.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account role is inactive",
        )
    tokens = _generate_token_pair(user, db)
    db.commit()
    return success_response(
        message="Login successful",
        data={"user": _user_data(user), **tokens},
    )


@router.post("/refresh")
def refresh(data: RefreshTokenRequest, db: Session = Depends(get_db)):
    token_hash = _hash_refresh_token(data.refresh_token)
    stored = (
        db.query(RefreshToken)
        .filter(RefreshToken.token_hash == token_hash)
        .with_for_update()
        .first()
    )
    if not stored:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    now = datetime.now(UTC)
    expires_at = stored.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=UTC)
    if stored.revoked_at is not None:
        raise HTTPException(status_code=401, detail="Refresh token has been revoked")
    if expires_at <= now:
        raise HTTPException(status_code=401, detail="Refresh token has expired")
    user = db.query(User).filter(User.id == stored.user_id).first()
    if not user or not user.role.is_active:
        raise HTTPException(status_code=401, detail="User account is unavailable")
    stored.revoked_at = now
    tokens = _generate_token_pair(user, db)
    db.commit()
    return success_response(
        message="Token refreshed successfully",
        data=tokens,
    )


@router.post("/logout")
def logout(data: LogoutRequest, db: Session = Depends(get_db)):
    token_hash = _hash_refresh_token(data.refresh_token)
    stored = (
        db.query(RefreshToken)
        .filter(RefreshToken.token_hash == token_hash)
        .with_for_update()
        .first()
    )
    if not stored:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    if stored.revoked_at is not None:
        raise HTTPException(status_code=401, detail="Refresh token already revoked")
    stored.revoked_at = datetime.now(UTC)
    db.commit()
    return success_response(message="Logout successful", data={})


@router.post("/register", status_code=201)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db),
    actor: User = Depends(get_current_admin),
):
    role = db.query(Role).filter(
        Role.id == data.role_id, Role.is_active.is_(True)
    ).first()
    if not role:
        raise HTTPException(status_code=400, detail="Invalid or inactive role_id")
    if role.role_name.casefold() != "employee" and actor.role.role_name.casefold() != "super_admin":
        raise HTTPException(
            status_code=403,
            detail="Only a Super Admin can register a user with this role",
        )
    if db.query(User).filter(User.username.ilike(data.username)).first():
        raise HTTPException(status_code=409, detail="Username already exists")
    user = User(
        username=data.username,
        password_hash=hash_password(data.password),
        role_id=role.id,
        employee_id=None,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return success_response(
        message="User registered successfully",
        data=_user_data(user),
        status_code=201,
    )


@router.patch("/users/{user_id}/role")
def update_user_role(
    user_id: int,
    data: RoleUpdateRequest,
    db: Session = Depends(get_db),
    _actor: User = Depends(get_current_super_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    role = db.query(Role).filter(
        Role.id == data.role_id, Role.is_active.is_(True)
    ).first()
    if not role:
        raise HTTPException(status_code=400, detail="Invalid or inactive role_id")
    user.role_id = role.id
    db.commit()
    db.refresh(user)
    return success_response(
        message="User role updated successfully",
        data=_user_data(user),
    )
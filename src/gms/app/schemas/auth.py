from pydantic import BaseModel


class LoginRequest(BaseModel):
    first_name: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    employee_id: int | None

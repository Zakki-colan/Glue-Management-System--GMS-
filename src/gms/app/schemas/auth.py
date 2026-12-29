from pydantic import BaseModel, Field, field_validator
from gms.app.common.validation import valid_email


class LoginRequest(BaseModel):
    email: str = Field(max_length=130)
    password: str = Field(min_length=4, max_length=50)

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        return valid_email(value)


class TokenResponse(BaseModel):
    role: str
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    employee_id: int | None
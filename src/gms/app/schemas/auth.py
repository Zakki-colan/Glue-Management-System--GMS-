from pydantic import BaseModel, Field, StrictStr, field_validator

from gms.app.common.validation import clean_text


class LoginRequest(BaseModel):
    first_name: StrictStr = Field(min_length=1, max_length=80)
    password: StrictStr = Field(min_length=4, max_length=50)

    @field_validator("first_name")
    @classmethod
    def validate_first_name(cls, value: str) -> str:
        return clean_text(value, "first_name", max_length=80)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    employee_id: int | None

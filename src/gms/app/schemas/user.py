from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr, field_validator

from gms.app.common.validation import clean_text


class UserCreate(BaseModel):
    username: StrictStr = Field(min_length=2, max_length=70)
    password: StrictStr = Field(min_length=4, max_length=50)
    role_id: StrictInt = Field(gt=0)
    employee_id: StrictInt | None = Field(default=None, gt=0)

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        return clean_text(value, "username", min_length=2, max_length=70)


class UserUpdate(BaseModel):
    username: StrictStr | None = Field(default=None, min_length=2, max_length=70)
    password: StrictStr | None = Field(default=None, min_length=4, max_length=50)
    role_id: StrictInt | None = Field(default=None, gt=0)
    employee_id: StrictInt | None = Field(default=None, gt=0)

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str | None) -> str | None:
        if value is None:
            return value
        return clean_text(value, "username", min_length=2, max_length=70)


class UserResponse(BaseModel):
    id: int
    username: str
    role_id: int
    employee_id: int | None = None

    model_config = ConfigDict(from_attributes=True)

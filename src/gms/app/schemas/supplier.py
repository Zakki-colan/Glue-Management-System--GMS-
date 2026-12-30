from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator
from gms.app.common.response import APIResponse
from gms.app.common.validation import clean_optional_text, clean_text
from gms.app.common.pagination import PaginatedResponse

class SupplierCreate(BaseModel):
    
    supplier_code: str = Field(min_length=1, max_length=35)
    supplier_name: str = Field(min_length=1, max_length=120)
    contact_person: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    state: str | None = None
    country: str | None = None
    payment_terms: str | None = None

    @field_validator("supplier_code")
    @classmethod
    def validate_code(cls, value):
        return clean_text(value, "Supplier code", max_length=35, uppercase=True)

    @field_validator("supplier_name")
    @classmethod
    def validate_name(cls, value):
        return clean_text(value, "Supplier name", max_length=120)

    @field_validator(
        "contact_person", "phone", "address",
        "city", "state", "country", "payment_terms"
        )
    @classmethod
    def validate_optional_fields(cls, value):
        return clean_optional_text(value, "Field")

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        value = clean_optional_text(value, "Email", max_length=120)
        if value and "@" not in value:
            raise ValueError("Enter a valid email address")
        return value.lower() if value else None

class SupplierUpdate(BaseModel):
    supplier_name: str | None = Field(default=None, max_length=120)
    contact_person: str | None = None
    email: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    state: str | None = None
    country: str | None = None
    payment_terms: str | None = None

    @field_validator("supplier_name")
    @classmethod
    def validate_name(cls, value):
        if value is None:
            return value
        return clean_text(value, "Supplier name", max_length=120)

    @field_validator(
        "contact_person", "phone", "address",
        "city", "state", "country", "payment_terms"
    )
    @classmethod
    def validate_optional_fields(cls, value):
        return clean_optional_text(value, "Field")

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        value = clean_optional_text(value, "Email", max_length=120)
        if value and "@" not in value:
            raise ValueError("Enter a valid email address")
        return value.lower() if value else None

class SupplierResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    supplier_code: str
    supplier_name: str
    contact_person: str | None
    email: str | None
    phone: str | None
    address: str | None
    city: str | None
    state: str | None
    country: str | None
    payment_terms: str | None
    is_active: bool
    created_at: datetime

class SupplierMaterialCreate(BaseModel):
    raw_material_id: int = Field(gt=0)
    supplier_material_code: str | None = Field(default=None, max_length=50)
    unit_price: Decimal = Field(default=Decimal("0.00"), ge=0)
    lead_time_days: int = Field(default=0, ge=0)
    is_preferred: bool = False

    @field_validator("supplier_material_code")
    @classmethod
    def validate_material_code(cls, value):
        return clean_optional_text(value, "Supplier material code")


class SupplierMaterialResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    supplier_id: int
    raw_material_id: int
    supplier_material_code: str | None
    unit_price: Decimal
    lead_time_days: int
    is_preferred: bool


PaginatedSupplierResponse = PaginatedResponse[SupplierResponse]
SupplierCreateResponse = APIResponse[SupplierResponse]
SupplierListResponse = APIResponse[PaginatedSupplierResponse]
SupplierDeleteResponse = APIResponse[SupplierResponse | None]
SupplierMaterialResponseBody = APIResponse[SupplierMaterialResponse]
SupplierMaterialListResponse = APIResponse[list[SupplierMaterialResponse]]
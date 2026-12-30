from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator
from gms.app.common.response import APIResponse
from gms.app.common.pagination import PaginatedResponse
from gms.app.common.validation import clean_optional_text, clean_text

class ProductCreate(BaseModel):
    
    product_code: str = Field(min_length=2, max_length=50)
    product_name: str = Field(min_length=2, max_length=150)
    category: str = Field(min_length=2, max_length=70)
    description: str | None = None
    packaging_size: Decimal = Field(gt=0)
    packaging_unit: str = Field(min_length=1, max_length=30)
    selling_price: Decimal = Field(default=Decimal("0"), ge=0)
    
    @field_validator("product_code")
    @classmethod
    def validate_product_code(cls, value):
        return clean_text(
            value,
            "product_code",
            max_length=35,
            uppercase=True
        )

    @field_validator(
        "product_name",
        "category",
        "packaging_unit")
    
    @classmethod
    def validate_text_fields(cls, value, info):
        return clean_text(value, info.field_name)

    @field_validator("description")
    @classmethod
    def validate_description(cls, value):
        return clean_optional_text(value, "description")
    
class ProductUpdate(BaseModel):
    
    product_name: str | None = Field(default=None, min_length=2, max_length=150)
    category: str | None  = Field(default=None, min_length=2, max_length=70)
    description: str | None = None
    packaging_size: Decimal | None = Field(default=None, gt=0)
    packaging_unit: str | None = Field(default=None, min_length=1, max_length=30)
    selling_price: Decimal | None = Field(default=None, ge=0)
    
    @field_validator(
        "product_name",
        "category",
        "packaging_unit")
    
    @classmethod
    def validate_text_fields(cls, value, info):
        if value is None:
            return value
        return clean_text(value, info.field_name)

    @field_validator("description")
    @classmethod
    def validate_description(cls, value):
        return clean_optional_text(value, "description")
    
class ProductResponse(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    product_code: str
    product_name: str
    category: str
    description: str | None
    packaging_size: Decimal
    packaging_unit: str
    selling_price: Decimal
    is_active: bool
    created_at: datetime
    
PaginatedProductResponse = PaginatedResponse[ProductResponse]
ProductCreateResponse = APIResponse[ProductResponse]
ProductListResponse = APIResponse[PaginatedProductResponse]
ProductDeleteResponse = APIResponse[ProductResponse | None]
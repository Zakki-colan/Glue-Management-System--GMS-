from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from decimal import Decimal
from gms.app.common.pagination import PaginatedResponse
from gms.app.common.validation import clean_optional_text, clean_text
from gms.app.common.response import APIResponse

class RawMaterialCreate(BaseModel):
    
    material_code: str = Field(min_length=1, max_length=40)
    material_name: str = Field(min_length=1, max_length=90)
    category: str = Field(min_length=2, max_length=100)
    unit: str = Field(min_length=2, max_length=60)
    opening_stock: Decimal = Field(default=Decimal("0"), gt=0)
    minimum_stock: Decimal = Field(default=Decimal("0"), gt=0)
    unit_cost: Decimal = Field(default=Decimal("0"), gt=0)
    storage_location: str | None = Field(default=None, max_length=100)
    description: str | None = None
    
    @field_validator("material_code")
    @classmethod
    def validate_material_code(cls, value):
        return clean_text(
            value, "material_code", max_length=35, uppercase=True)

    @field_validator("material_name", "category", "unit")
    @classmethod
    def validate_text_fields(cls, value, info):
        return clean_text(value, info.field_name)

    @field_validator("storage_location", "description")
    @classmethod
    def validate_optional_fields(cls, value, info):
        return clean_optional_text(value, info.field_name)


class RawMaterialUpdate(BaseModel):
    
    material_name: str | None = Field(default=None, min_length=1, max_length=90)
    category: str | None = Field(default=None, min_length=2, max_length=100)
    unit: str | None = Field(default=None, min_length=2, max_length=60)
    minimum_stock: Decimal | None = Field(default=None, gt=0)
    unit_cost: Decimal | None = Field(default=None, gt=0)
    storage_location: str | None = Field(default=None, max_length=100)
    description: str | None = None
    
    @field_validator("material_name", "category", "unit")
    @classmethod
    def validate_text_fields(cls, value, info):
        if value is None:
            return value
        return clean_text(value, info.field_name)

    @field_validator("storage_location", "description")
    @classmethod
    def validate_optional_fields(cls, value, info):
        return clean_optional_text(value, info.field_name)

class RawMaterialResponse(BaseModel):
    
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    material_code: str
    material_name: str
    category: str
    unit: str
    current_stock: Decimal
    minimum_stock: Decimal
    unit_cost: Decimal
    storage_location: str | None
    description: str | None
    is_active: bool
    created_at: datetime
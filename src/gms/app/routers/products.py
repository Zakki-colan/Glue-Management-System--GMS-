from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from gms.app.common.pagination import PaginationParams, pagination_params
from gms.app.dependencies.auth import  require_roles
from gms.app.dependencies.database import get_db
from gms.app.models.user import User
from gms.app.schemas.product import ProductCreate, ProductUpdate, ProductCreateResponse, ProductDeleteResponse, ProductListResponse
from gms.app.services.product import activate_product, get_all_product, get_product, create_product, update_product, deactivate_product

router = APIRouter(prefix="/products", tags=["Products Management"])

@router.post("/", status_code=201, response_model=ProductCreateResponse)

def add_product( data: ProductCreate, db: Session = Depends(get_db), user: User = Depends(require_roles("admin", "manager")),):
    return create_product(db, data)

@router.get("/", response_model=ProductListResponse)

def list_products( pagination: PaginationParams = Depends(pagination_params), db: Session = Depends(get_db)):
    return get_all_product(db, pagination)

@router.get("/{product_id}", response_model=ProductCreateResponse)

def get_product_route( product_id: int, db: Session = Depends(get_db)):
    return get_product(db, product_id)

@router.put("/{product_id}", response_model=ProductCreateResponse)

def edit_product( product_id: int, data: ProductUpdate, db: Session = Depends(get_db), user: User = Depends(require_roles("admin", "manager"))):
    return update_product(db, product_id, data)

@router.delete( "/{product_id}", response_model=ProductDeleteResponse)

def remove_product(product_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles("admin"))):
    return deactivate_product(db, product_id)

@router.put("/{product_id}/activate", response_model=ProductCreateResponse)

def activate_product_route( product_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles("admin"))):
    return activate_product(db, product_id)
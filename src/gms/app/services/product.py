from fastapi import HTTPException
from sqlalchemy.orm import Session
from gms.app.common.pagination import PaginationParams, paginate_query, pagination_params, paginated_response
from gms.app.common.response import success_response
from gms.app.models.product import Product
from gms.app.schemas.product import ProductCreate, ProductUpdate

def create_product(db:Session, data: ProductCreate):
    existing_product = db.query(Product).filter(
        Product.product_code == data.product_code
    ).first()
    
    if existing_product:
        raise HTTPException(status_code=409, detail="Product Code is already exists")
    
    new_product = Product(
        product_code = data.product_code,
        product_name = data.product_name,
        category = data.category,
        description = data.description,
        packaging_size = data.packaging_size,
        packaging_unit = data.packaging_unit,
        selling_price = data.selling_price,
    )
    db.add(new_product)
    
    try:
        db.commit()
        db.refresh(new_product)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="This data is duplicate or invalid data")
    
    return success_response(message="Product is Created Successfully", data=new_product, status_code=201)

def get_product(db: Session, product_id: int):
    
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="This Product Is not Found")
    
    return success_response(message="Product retrieved successfully", data=product)

def get_all_product(db: Session, pagination: PaginationParams):
    
    query = db.query(Product).filter(
        Product.is_active == True
    ).order_by(Product.id)
    
    products, total = paginate_query(query, pagination)
    result = paginated_response(products, total, pagination)
    
    return success_response(message="Products retrieved successfully", data=result)

def update_product(db:Session, product_id: int, data: ProductUpdate):
    
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product Not Found")
    
    update_product = data.model_dump(exclude_unset=True)
    
    if not update_product:
        raise HTTPException(status_code=400, detail="No Data Update Producted")
    
    for field, value in update_product.items():
        setattr(product, field, value)
    
    try:
        db.commit()
        db.refresh(product)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="This data is duplicate or invalid data")
    
    return success_response(message="Product updated successfully", data=product)

def deactivate_product(db: Session, product_id: int):
    
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="product not Found")
    
    Product.is_active = True
    
    db.commit()
    db.refresh(product)
    
    return success_response(message="Producte Deactivated successfully", data=None)

def activate_product(db: Session, product_id: int):
    
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not Found")
    
    if product.is_active:
        raise HTTPException(status_code=400, detail="This Product is already active")
    
    product.is_active = True
    
    db.commit()
    db.refresh(product)
    
    return success_response(message="Product Active Successfully", data=product)
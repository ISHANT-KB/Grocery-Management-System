from fastapi import APIRouter, Depends, HTTPException
from app.schemas.product import ProductCreate

router = APIRouter()

products =[]

@router.post("/products")
def create_product(product: ProductCreate):
    products.append(product)
    return {
            "message": "Product created successfully",
            "product": product
            }
@router.get("/products")
def get_products():
    return {    "products": products
            }
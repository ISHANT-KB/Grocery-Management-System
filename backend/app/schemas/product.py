from pydantic import BaseModel
# from typing import Optional

class ProductBase(BaseModel):
    name: str
    quantity: int
    price: float
    category: str

class ProductCreate(ProductBase):
    pass
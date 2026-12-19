from pydantic import BaseModel
from typing import Optional


class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category: Optional[str] = None
    image_url: Optional[str] = None
    model_url: Optional[str] = None
    in_stock: bool = True
    material: Optional[str] = None
    color_options: Optional[str] = None
    significance: Optional[str] = None
    specs: Optional[str] = None


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None
    image_url: Optional[str] = None
    model_url: Optional[str] = None
    in_stock: Optional[bool] = None
    material: Optional[str] = None
    color_options: Optional[str] = None


class ProductOut(ProductBase):
    id: int

    class Config:
        from_attributes = True

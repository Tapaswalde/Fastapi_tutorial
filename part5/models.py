import datetime
from enum import Enum

from sqlmodel import SQLModel,Field

class ProductCategory(str,Enum):
    ELECTRONICS = "electronics"
    CLOTHING = "clothing"
    ACCESSORIES = "accessories"
    PERIPHERALS = "peripherals"

class Product(SQLModel,table=True):
    __tablename__ = "products"
    id: int = Field(default=None, primary_key=True)
    name: str =Field(max_length=100)
    price: float = Field(gt=0)
    stock: int = Field(gt=0)
    category: ProductCategory
    created_at: datetime = Field(default_factory=datetime.now)
    #default_factory runs the method for every new instance
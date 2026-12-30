from enum import Enum
import random
from pydantic import BaseModel, Field


def random_warehouse() -> int:
    return random.randint(1, 5)




class BaseProduct(BaseModel):
    name: str = Field(
        description="Product title",
        min_length=3,
        max_length=100,
    )
    price: float = Field(
        description="Price in USD",
        gt=0,
        le=1000,
    )
    stock: int = Field(
        description="Units available in warehouse",
        ge=0,  # Changed to ge=0 if you want to allow 0 for 'out_of_stock'
    )
 


class ProductCreate(BaseProduct):
    pass


class ProductRead(BaseProduct):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        description="Product title",
        min_length=3,
        max_length=100,
    )
    price: float | None = Field(
        default=None,
        description="Price in USD",
        gt=0,
        le=1000,
    )
    stock: int | None = Field(
        default=None,
        description="Units available in warehouse",
        ge=0,
    )


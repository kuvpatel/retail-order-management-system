from decimal import Decimal

from pydantic import BaseModel


class ProductResponse(BaseModel):
    product_id: int
    product_name: str
    category_id: int
    category_name: str
    price: Decimal
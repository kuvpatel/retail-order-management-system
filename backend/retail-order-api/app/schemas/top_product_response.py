from decimal import Decimal

from pydantic import BaseModel


class TopProductResponse(BaseModel):
    rank: int

    product_id: int
    product_name: str
    category_name: str

    units_sold: int
    revenue: Decimal
    order_count: int
from decimal import Decimal

from pydantic import BaseModel


class CategorySalesResponse(BaseModel):
    rank: int

    category_id: int
    category_name: str

    units_sold: int
    revenue: Decimal
    order_count: int
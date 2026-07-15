from decimal import Decimal

from pydantic import BaseModel


class DashboardResponse(BaseModel):
    customer_count: int
    product_count: int
    order_count: int

    total_revenue: Decimal
    average_order_value: Decimal
from decimal import Decimal

from pydantic import BaseModel


class TopCustomerResponse(BaseModel):
    customer_id: int
    customer_name: str
    total_spend: Decimal
    total_orders: int
from pydantic import BaseModel, ConfigDict
from datetime import datetime
from decimal import Decimal
from typing import List
from app.schemas.customer_item_response import OrderItemResponse

class CustomerOrderResponse(BaseModel):
    order_id: int
    order_date: datetime
    total_amount: Decimal
    items: List[OrderItemResponse]
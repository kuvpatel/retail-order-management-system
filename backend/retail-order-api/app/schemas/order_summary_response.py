from datetime import datetime
from decimal import Decimal
from typing import List

from pydantic import BaseModel


class OrderSummaryResponse(BaseModel):
    order_id: int
    customer_id: int
    order_date: datetime
    total_amount: Decimal

    item_count: int
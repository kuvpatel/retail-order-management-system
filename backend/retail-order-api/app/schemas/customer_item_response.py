from decimal import Decimal
from pydantic import BaseModel, ConfigDict
from datetime import datetime

class OrderItemResponse(BaseModel):
    product_name: str
    category_name: str
    quantity: int
    unit_price: Decimal
    line_total: Decimal
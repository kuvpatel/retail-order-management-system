from abc import ABC, abstractmethod
from app.schemas.customer_order_response import CustomerOrderResponse
from typing import List, Optional

class IOrderService(ABC):

    @abstractmethod
    def get_all_orders(self) -> List[CustomerOrderResponse]:
        pass

    @abstractmethod
    def get_order_by_id(self, order_id: int) -> Optional[CustomerOrderResponse]:
        pass

    @abstractmethod
    def get_orders_by_customer_id(self, customer_id: int) -> List[CustomerOrderResponse]:
        pass
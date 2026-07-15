from abc import ABC, abstractmethod
from typing import List, Optional

from app.models.order import Order

class IOrderRepository(ABC):

    @abstractmethod
    def get_all_orders(self) -> List[Order]:
        pass

    @abstractmethod
    def get_by_id(self, order_id: int) -> Optional[Order]:
        pass

    @abstractmethod
    def get_by_customer_id(self, customer_id: int) -> List[Order]:
        pass
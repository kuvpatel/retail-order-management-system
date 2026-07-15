from abc import ABC
from abc import abstractmethod

from app.models.product import Product

class IProductRepository(ABC):

    @abstractmethod
    def get_all(self) -> list[Product]:
        pass

    @abstractmethod
    def get_by_category(
        self,
        category_id: int
    ) -> list[Product]:
        pass
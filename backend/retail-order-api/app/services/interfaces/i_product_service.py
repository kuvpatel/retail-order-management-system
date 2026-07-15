from abc import ABC
from abc import abstractmethod

from app.schemas.product_response import (
    ProductResponse
)


class IProductService(ABC):

    @abstractmethod
    def get_all_products(
        self
    ) -> list[ProductResponse]:
        pass

    @abstractmethod
    def get_products_by_category(
        self,
        category_id: int
    ) -> list[ProductResponse]:
        pass
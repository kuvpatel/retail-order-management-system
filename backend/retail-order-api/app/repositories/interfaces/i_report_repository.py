from abc import ABC
from abc import abstractmethod
from typing import Any

class IReportRepository(ABC):

    @abstractmethod
    def get_dashboard_statistics(self):
        pass

    @abstractmethod
    def get_top_spenders(
        self,
        limit: int
    ) -> list[Any]:
        pass

    @abstractmethod
    def get_top_selling_products(
    self,
    limit: int
    ) -> list[Any]:
        pass

    @abstractmethod
    def get_category_sales(
        self
    ) -> list[Any]:
        pass
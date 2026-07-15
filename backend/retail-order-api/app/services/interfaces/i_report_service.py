from abc import ABC
from abc import abstractmethod

from app.schemas.dashboard_response import (
    DashboardResponse
)

from app.schemas.top_customer_response import (
    TopCustomerResponse
)

from app.schemas.top_product_response import (
    TopProductResponse
)

from app.schemas.category_sales_response import (
    CategorySalesResponse
)

class IReportService(ABC):

    @abstractmethod
    def get_dashboard_statistics(
        self
    ) -> DashboardResponse:
        pass
    
    @abstractmethod
    def get_top_spenders(
        self,
        limit: int
    ) -> list[TopCustomerResponse]:
        pass

    @abstractmethod
    def get_top_selling_products(
        self,
        limit: int
    ) -> list[TopProductResponse]:
        pass

    @abstractmethod
    def get_category_sales(
        self
    ) -> list[CategorySalesResponse]:
        pass
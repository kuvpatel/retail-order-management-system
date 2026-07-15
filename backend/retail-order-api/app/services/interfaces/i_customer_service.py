from abc import ABC, abstractmethod

from app.schemas.customer_response import CustomerResponse
from app.schemas.paged_response import PagedResponse
from app.schemas.customer_request import UpdateCustomerRequest


class ICustomerService(ABC):

    @abstractmethod
    def get_customers(
        self,
        location: str | None,
        search: str | None,
        page: int,
        page_size: int,
    ) -> PagedResponse[CustomerResponse]:
        pass

    @abstractmethod
    def get_customer_by_id(
        self,
        customer_id: int
    ) -> CustomerResponse | None:
        pass

    @abstractmethod
    def update_customer(
        self,
        customer_id: int,
        data: UpdateCustomerRequest
    ) -> CustomerResponse | None:
        pass

    @abstractmethod
    def delete_customer(self, customer_id: int) -> bool:
        pass
from abc import ABC, abstractmethod

from app.models.customer import Customer
from app.core.paged_result import PagedResult
from app.schemas.update_customer_request import UpdateCustomerRequest
from app.schemas.create_customer_request import CreateCustomerRequest

class ICustomerRepository(ABC):

    @abstractmethod
    def get_customers(
        self,
        location: str | None,
        search: str | None,
        page: int,
        page_size: int,
        sort_by: str,
        direction: str,
    ) -> PagedResult[Customer]:
        pass

    @abstractmethod
    def get_by_id(self, customer_id: int) -> Customer | None:
        pass

    @abstractmethod
    def update(self, customer_id: int, data: UpdateCustomerRequest) -> Customer | None:
        pass

    @abstractmethod
    def delete(self, customer_id: int) -> bool:
        pass

    @abstractmethod
    def create_customer(self, request: CreateCustomerRequest) -> Customer:
        pass
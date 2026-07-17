import logging

from app.models.customer import Customer

from app.repositories.interfaces.i_customer_repository import (
    ICustomerRepository,
)

from app.schemas.create_customer_request import CreateCustomerRequest
from app.schemas.customer_response import CustomerResponse
from app.schemas.paged_response import PagedResponse
from app.schemas.paging_response import PagingResponse

from app.services.interfaces.i_customer_service import (
    ICustomerService,
)

logger = logging.getLogger(__name__)


class CustomerService(ICustomerService):

    def __init__(self, repository: ICustomerRepository):
        self.customer_repository = repository

    # -----------------------------------------------------
    # GET CUSTOMERS (PAGED)
    # -----------------------------------------------------
    def get_customers(
        self,
        location: str | None,
        search: str | None,
        page: int,
        page_size: int,
        sort_by: str,
        direction: str
    ) -> PagedResponse[CustomerResponse]:

        result = self.customer_repository.get_customers(
            location=location,
            search=search,
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            direction=direction
        )

        return PagedResponse(
            items=[
                self._map_customer(c)
                for c in result.items
            ],
            paging=PagingResponse(
                page=result.paging.page,
                page_size=result.paging.page_size,
                total_count=result.paging.total_count,
                total_pages=result.paging.total_pages,
            ),
        )

    # -----------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------
    def get_customer_by_id(
        self,
        customer_id: int,
    ) -> CustomerResponse | None:

        customer = self.customer_repository.get_by_id(customer_id)

        if not customer:
            return None

        return self._map_customer(customer)

    # -----------------------------------------------------
    # MAPPER
    # -----------------------------------------------------
    @staticmethod
    def _map_customer(customer: Customer) -> CustomerResponse:

        return CustomerResponse(
            id=customer.customer_id,
            firstName=customer.first_name,
            lastName=customer.last_name,
            email=customer.email,
            city=customer.city,
            country=customer.country,
            dateCreated=customer.created_date,
        )
    
    from app.schemas.update_customer_request import UpdateCustomerRequest

    def update_customer(
        self,
        customer_id: int,
        data: UpdateCustomerRequest
    ) -> CustomerResponse | None:

        logger.info(
            "Updating customer",
            extra={"customer_id": customer_id}
        )

        customer = self.customer_repository.update(customer_id, data)

        if customer is None:
            return None

        return self._map_customer(customer)
    
    def delete_customer(self, customer_id: int) -> bool:
        try:
            return self.customer_repository.delete(customer_id)
        except Exception as ex:
            logger.warning(
                "Delete blocked",
                extra={"customer_id": customer_id, "error": str(ex)}
            )
            raise

    def create_customer(self, request: CreateCustomerRequest) -> CustomerResponse:

        customer = self.customer_repository.create_customer(request)

        return CustomerResponse(
            id=customer.customer_id,
            firstName=customer.first_name,
            lastName=customer.last_name,
            email=customer.email,
            city=customer.city,
            country=customer.country,
            dateCreated=customer.created_date,
        )

        # return CustomerResponse.model_validate(customer) 
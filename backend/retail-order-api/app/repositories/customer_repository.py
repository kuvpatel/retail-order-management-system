import logging

from sqlalchemy import func, or_
from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.schemas.update_customer_request import UpdateCustomerRequest
from app.models.customer import Customer
from app.core.paged_result import PagedResult
from app.core.paging import Paging
from app.schemas.create_customer_request import CreateCustomerRequest
from app.repositories.interfaces.i_customer_repository import (
    ICustomerRepository,
)

logger = logging.getLogger(__name__)


class CustomerRepository(ICustomerRepository):

    def __init__(self, db: Session):
        self.db = db

    # -----------------------------------------------------
    # PAGED QUERY
    # -----------------------------------------------------
    def get_customers(
        self,
        location: str | None,
        search: str | None,
        page: int,
        page_size: int,
        sort_by: str,
        direction: str,
    ) -> PagedResult[Customer]:

        logger.info(
            "Fetching customers",
            extra={
                "location": location,
                "search": search,
                "page": page,
                "page_size": page_size,
                "sort_by": sort_by,
                "direction": direction,
            },
        )

        query = self.db.query(Customer)

        # location filter
        if location:
            query = query.filter(
                func.lower(Customer.city) == location.lower()
            )

        # search filter
        if search:
            pattern = f"%{search.lower()}%"

            query = query.filter(
                or_(
                    func.lower(Customer.first_name).like(pattern),
                    func.lower(Customer.last_name).like(pattern),
                    func.lower(Customer.email).like(pattern),
                )
            )

        total_count = query.count()

        sort_columns = {
            "firstName": Customer.first_name,
            "lastName": Customer.last_name,
            "email": Customer.email,
            "city": Customer.city,
            "country": Customer.country,
            "dateCreated": Customer.created_date,
        }

        sort_column = sort_columns.get(
            sort_by,
            Customer.last_name,
        )

        if direction.lower() == "desc":
            query = query.order_by(sort_column.desc())
        else:
            query = query.order_by(sort_column.asc())

        customers = (
            query
            .offset((page - 1) * page_size)
            .limit(page_size)
            .all()
        )

        logger.info(
            "Customers returned",
            extra={
                "count": len(customers),
                "total_count": total_count,
            },
        )

        total_pages = (
            (total_count + page_size - 1) // page_size
            if total_count > 0 else 0
        )

        return PagedResult(
            items=customers,
            paging=Paging(
                page=page,
                page_size=page_size,
                total_count=total_count,
                total_pages=total_pages,
            ),
        )

    # -----------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------
    def get_by_id(
        self,
        customer_id: int,
    ) -> Customer | None:

        return (
            self.db.query(Customer)
            .filter(Customer.customer_id == customer_id)
            .first()
        )
    
    from app.schemas.update_customer_request import UpdateCustomerRequest

    def update(self, customer_id: int, data: UpdateCustomerRequest) -> Customer | None:

        customer = (
            self.db.query(Customer)
            .filter(Customer.customer_id == customer_id)
            .first()
        )

        if not customer:
            return None

        customer.first_name = data.first_name
        customer.last_name = data.last_name
        customer.email = data.email
        customer.city = data.city
        customer.country = data.country

        self.db.commit()
        self.db.refresh(customer)

        return customer
    
    def delete(self, customer_id: int) -> bool:

        customer = (
            self.db.query(Customer)
            .filter(Customer.customer_id == customer_id)
            .first()
        )

        if not customer:
            return False

        # 🚨 CHECK FOR ORDERS FIRST
        if customer.orders and len(customer.orders) > 0:
            raise Exception("Cannot delete customer with existing orders")

        self.db.delete(customer)
        self.db.commit()

        return True
    
    def create_customer(self, request: CreateCustomerRequest) -> Customer:

        customer = Customer(
            first_name=request.first_name,
            last_name=request.last_name,
            email=request.email,
            city=request.city,
            country=request.country
        )

        self.db.add(customer)
        self.db.commit()
        self.db.refresh(customer)

        return customer
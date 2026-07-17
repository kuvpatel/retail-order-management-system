from fastapi import (
    APIRouter,
    Depends,
    Query,
    Path,
    HTTPException,
    status
)

from app.dependencies.dependencies import get_customer_service
from app.services.interfaces.i_customer_service import ICustomerService
from app.schemas.create_customer_request import CreateCustomerRequest
from app.schemas.customer_response import CustomerResponse
from app.services.customer_service import CustomerService
from app.schemas.update_customer_request import UpdateCustomerRequest


from app.dependencies.dependencies import get_order_service
from app.schemas.customer_order_response import CustomerOrderResponse
from app.services.order_service import OrderService
from app.schemas.paged_response import PagedResponse

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.get(
    "",
    response_model=PagedResponse[CustomerResponse],
    summary="Get customers"
)
def get_customers(
    location: str | None = Query(None),
    search: str | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, alias="pageSize", ge=1, le=100),
    service: CustomerService = Depends(get_customer_service),
    sort_by: str = Query(
        default="lastName",
        alias="sortBy"),
    direction: str = Query(
        default="asc",
        pattern="^(asc|desc)$"
),

):
    return service.get_customers(
        location=location,
        search=search,
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        direction=direction,
    )

@router.get(
    "/{customer_id}",
    response_model=CustomerResponse,
    summary="Get customer by id"
)
def get_customer(
    customer_id: int = Path(..., gt=0),
    service: CustomerService = Depends(get_customer_service)
):
    
    customer = (
        service.get_customer_by_id(
            customer_id
        )
    )

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.get(
    "/{customer_id}/orders",
    response_model=list[CustomerOrderResponse],
    summary="Get orders by customer id"
)
def get_customer_orders(
    customer_id: int = Path(..., gt=0),
    service: OrderService = Depends(get_order_service)
):
    return service.get_orders_by_customer_id(customer_id)


@router.put(
    "/{customer_id}",
    response_model=CustomerResponse,
    summary="Update customer"
)
def update_customer(
    customer_id: int = Path(..., gt=0),
    payload: UpdateCustomerRequest = ...,
    service: CustomerService = Depends(get_customer_service)
):
    updated = service.update_customer(customer_id, payload)

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return updated

from fastapi import HTTPException

@router.delete("/{customer_id}")
def delete_customer(customer_id: int, service: CustomerService = Depends(get_customer_service)):

    try:
        deleted = service.delete_customer(customer_id)

        if not deleted:
            raise HTTPException(404, "Customer not found")

        return {"message": "Customer deleted successfully"}

    except Exception as ex:
        raise HTTPException(
            status_code=400,
            detail=str(ex)
        )
    
@router.post(
    "",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_customer(
    request: CreateCustomerRequest,
    service: ICustomerService = Depends(get_customer_service)
):
    return service.create_customer(request)
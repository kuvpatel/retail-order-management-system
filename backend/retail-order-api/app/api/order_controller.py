from fastapi import APIRouter, Depends, Path, HTTPException

from app.dependencies.dependencies import get_order_service
from app.services.interfaces.i_order_service import IOrderService
from app.schemas.customer_order_response import CustomerOrderResponse
from app.schemas.order_summary_response import OrderSummaryResponse

router = APIRouter(prefix="/orders",tags=["Orders"])

# get all orders as full details
@router.get(
        "/full",
        response_model=list[CustomerOrderResponse], 
        summary="Get all orders (full details)")

def get_all_orders(service: IOrderService = Depends(get_order_service)):
    return service.get_all_orders()

# get order by id
@router.get(
    "/{order_id}",
    response_model=CustomerOrderResponse,
    summary="Get order by id"
)

def get_order_by_id(
    order_id: int = Path(..., gt=0),
    service: IOrderService = Depends(get_order_service)
):
    order = service.get_order_by_id(order_id)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order

# get all order as summary
@router.get(
    "",
    response_model=list[OrderSummaryResponse],
    summary="Get all orders (summary)"
)

def get_all_orders(service: IOrderService = Depends(get_order_service)):
    return service.get_all_orders_summary()
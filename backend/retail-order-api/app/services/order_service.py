from app.repositories.order_repository import OrderRepository
from app.repositories.interfaces.i_order_repository import IOrderRepository
from app.schemas.customer_order_response import CustomerOrderResponse
from app.schemas.customer_item_response import OrderItemResponse
from app.services.interfaces.i_order_service import IOrderService
from app.schemas.order_summary_response import OrderSummaryResponse

class OrderService(IOrderService):

    def __init__(self, order_repository: OrderRepository):
        self.order_repository = order_repository

    def _map_order(self, order):

        return CustomerOrderResponse(
            order_id=order.order_id,
            order_date=order.order_date,
            total_amount=order.total_amount,
            items=[
                OrderItemResponse(
                    product_name=item.product.product_name,
                    category_name=item.product.category.category_name,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    line_total=item.line_total
                )
                for item in order.items
            ]
        )

    def get_all_orders(self):
        orders = self.order_repository.get_all_orders()
        return [self._map_order(o) for o in orders]

    def get_order_by_id(self, order_id: int):
        order = self.order_repository.get_by_id(order_id)
        return self._map_order(order) if order else None

    def get_orders_by_customer_id(self, customer_id: int):
        orders = self.order_repository.get_by_customer_id(customer_id)
        return [self._map_order(o) for o in orders]
    
    def get_all_orders_summary(self):

        orders = self.order_repository.get_all_orders()

        return [
        OrderSummaryResponse(
            order_id=o.order_id,
            customer_id=o.customer_id,
            order_date=o.order_date,
            total_amount=o.total_amount,
            item_count=len(o.items)
        )
        for o in orders
    ]
import logging

from sqlalchemy import func
from sqlalchemy.orm import joinedload
from sqlalchemy.orm import Session
from app.repositories.interfaces.i_order_repository import IOrderRepository
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.product import Product

logger = logging.getLogger(__name__)

class OrderRepository(IOrderRepository):

    def __init__(self, db: Session):
        self.db = db

    def get_all_orders(self):
        return (
            self.db.query(Order)
            .options(
                joinedload(Order.items)
                .joinedload(OrderItem.product)
                .joinedload(Product.category)
            )
            .order_by(Order.order_date.desc())
            .all()
        )

    def get_by_id(self, order_id: int):
        return (
            self.db.query(Order)
            .options(
                joinedload(Order.items)
                .joinedload(OrderItem.product)
                .joinedload(Product.category)
            )
            .filter(Order.order_id == order_id)
            .first()
        )

    def get_by_customer_id(
        self,
        customer_id: int
    ) -> list[Order]:

        return (
            self.db.query(Order)
            .options(
                joinedload(Order.items)
                .joinedload(OrderItem.product)
                .joinedload(Product.category)
            )
            .filter(
                Order.customer_id == customer_id
            )
            .order_by(
                Order.order_date.desc()
            )
            .all()
        )
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.models.product import Product
from app.models.order import Order

from app.models.category import Category
from app.models.order_item import OrderItem
from sqlalchemy import func
from app.repositories.interfaces.i_report_repository import IReportRepository

class ReportRepository(IReportRepository):

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def get_dashboard_statistics(self):

        return {
            "customer_count":
                self.db.query(Customer).count(),

            "product_count":
                self.db.query(Product).count(),

            "order_count":
                self.db.query(Order).count(),

            "total_revenue":
                self.db.query(
                    func.coalesce(
                        func.sum(Order.total_amount),
                        0
                    )
                ).scalar(),

            "average_order_value":
                self.db.query(
                    func.coalesce(
                        func.avg(Order.total_amount),
                        0
                    )
                ).scalar()
        }
    

    def get_top_spenders(self,limit: int = 10):
        return (
            self.db.query(
                Customer.customer_id.label("customer_id"),
                (
                    Customer.first_name +
                    " " +
                    Customer.last_name
                ).label("customer_name"),

                func.sum(
                    Order.total_amount
                ).label("total_spend"),

                func.count(
                    Order.order_id
                ).label("total_orders")
            )
            .join(
                Order,
                Customer.customer_id == Order.customer_id
            )
            .group_by(
                Customer.customer_id,
                Customer.first_name,
                Customer.last_name
            )
            .order_by(
                func.sum(
                    Order.total_amount
                ).desc()
            )
            .limit(limit)
            .all()
        )
    
    def get_top_selling_products(self,limit: int = 10):
        return (
            self.db.query(
                Product.product_id.label(
                    "product_id"
                ),

                Product.product_name.label(
                    "product_name"
                ),

                Category.category_name.label(
                    "category_name"
                ),

                func.sum(
                    OrderItem.quantity
                ).label(
                    "units_sold"
                ),

                func.sum(
                    OrderItem.line_total
                ).label(
                    "revenue"
                ),

                func.count(
                    func.distinct(
                        OrderItem.order_id
                    )
                ).label(
                    "order_count"
                )
            )
            .join(
                OrderItem,
                Product.product_id ==
                OrderItem.product_id
            )
            .join(
                Category,
                Product.category_id ==
                Category.category_id
            )
            .group_by(
                Product.product_id,
                Product.product_name,
                Category.category_name
            )
            .order_by(
                func.sum(
                    OrderItem.quantity
                ).desc()
            )
            .limit(limit)
            .all()
    )

    def get_category_sales(self):

        return (
            self.db.query(
                Category.category_id.label(
                    "category_id"
                ),

                Category.category_name.label(
                    "category_name"
                ),

                func.sum(
                    OrderItem.quantity
                ).label(
                    "units_sold"
                ),

                func.sum(
                    OrderItem.line_total
                ).label(
                    "revenue"
                ),

                func.count(
                    func.distinct(
                        OrderItem.order_id
                    )
                ).label(
                    "order_count"
                )
            )
            .join(
                Product,
                Category.category_id ==
                Product.category_id
            )
            .join(
                OrderItem,
                Product.product_id ==
                OrderItem.product_id
            )
            .group_by(
                Category.category_id,
                Category.category_name
            )
            .order_by(
                func.sum(
                    OrderItem.line_total
                ).desc()
            )
            .all()
        )
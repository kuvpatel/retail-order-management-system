from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.customer_repository import CustomerRepository
from app.services.customer_service import CustomerService
from app.repositories.order_repository import OrderRepository
from app.services.order_service import OrderService
from app.services.interfaces.i_order_service import IOrderService
from app.services.interfaces.i_customer_service import ICustomerService
from app.services.interfaces.i_product_service import IProductService
from app.services.interfaces.i_report_service import IReportService
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService
from app.repositories.report_repository import ReportRepository
from app.services.report_service import ReportService


def get_customer_service(db: Session = Depends(get_db)) -> ICustomerService:
    repository = CustomerRepository(db)
    return CustomerService(repository)

def get_order_service(db: Session = Depends(get_db)) -> IOrderService:
    repository = OrderRepository(db)
    return OrderService(repository)

def get_product_service(db: Session = Depends(get_db)) -> IProductService:
    repository = ProductRepository(db)
    return ProductService(repository)

def get_report_service(db: Session = Depends(get_db)) -> IReportService:
    repository = ReportRepository(db)
    return ReportService(repository)
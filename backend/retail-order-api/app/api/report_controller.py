from fastapi import (
    APIRouter,
    Depends
)

from fastapi import Query
from app.dependencies.dependencies import get_report_service
from app.schemas.dashboard_response import DashboardResponse
from app.services.report_service import ReportService
from app.schemas.top_customer_response import TopCustomerResponse
from app.schemas.top_product_response import TopProductResponse
from app.schemas.category_sales_response import CategorySalesResponse

router = APIRouter(prefix="/reports",tags=["Reports"])
    
# get dashboard
@router.get(
    "/dashboard",
    response_model=DashboardResponse,
    summary="Get dashboard statistics"
)
def get_dashboard_statistics(
    service: ReportService = Depends(get_report_service)):
    return (
        service.get_dashboard_statistics()
    )

# get top customers
@router.get(
    "/customers/top-spenders",
    response_model=list[TopCustomerResponse],
    summary="Get top spending customers"
)
def get_top_spenders(
    limit: int = Query(
        10,
        gt=0,
        le=100
    ),
    service: ReportService = Depends(
        get_report_service
    )
):
    return service.get_top_spenders(limit)

# get top best sellers
@router.get(
    "/products/top-selling",
    response_model=list[TopProductResponse],
    summary="Get top selling products"
)
def get_top_selling_products(
    limit: int = Query(
        10,
        gt=0,
        le=100
    ),
    service: ReportService = Depends(
        get_report_service
    )
):
    return (
        service.get_top_selling_products(
            limit
        )
    )

# get sales category report
@router.get(
    "/categories/sales",
    response_model=list[CategorySalesResponse],
    summary="Get category sales report"
)
def get_category_sales(
    service: ReportService = Depends(
        get_report_service
    )
):
    return (
        service.get_category_sales()
    )
from app.repositories.interfaces.i_report_repository import (
    IReportRepository
)

from app.services.interfaces.i_report_service import (
    IReportService
)

from app.schemas.dashboard_response import (
    DashboardResponse
)

from app.schemas.top_customer_response import (
    TopCustomerResponse
)

from app.schemas.top_product_response import (
    TopProductResponse
)

from app.schemas.category_sales_response import (
    CategorySalesResponse
)

class ReportService(IReportService):

    def __init__(
        self,
        report_repository: IReportRepository
    ):
        self.report_repository = (
            report_repository
        )

    def get_dashboard_statistics(
        self
    ) -> DashboardResponse:

        stats = (
            self.report_repository
            .get_dashboard_statistics()
        )

        return DashboardResponse(
            customer_count=stats["customer_count"],
            product_count=stats["product_count"],
            order_count=stats["order_count"],
            total_revenue=stats["total_revenue"],
            average_order_value=stats[
                "average_order_value"
            ]
        )
    
    def get_top_spenders(self,limit: int = 10) -> list[TopCustomerResponse]:
        results = (
            self.report_repository
            .get_top_spenders(limit)
        )

        return [
        TopCustomerResponse(
            customer_id=row.customer_id,
            customer_name=row.customer_name,
            total_spend=row.total_spend,
            total_orders=row.total_orders
        )
        for row in results
    ]

    def get_top_selling_products(self, limit: int = 10, ) -> list[TopProductResponse]:
    
        results = (
            self.report_repository
            .get_top_selling_products(limit)
        )

        return [
            TopProductResponse(
                rank=index + 1,

                product_id=row.product_id,
                product_name=row.product_name,
                category_name=row.category_name,

                units_sold=row.units_sold,
                revenue=row.revenue,
                order_count=row.order_count
            )
            for index, row in enumerate(results)
        ]


    def get_category_sales(
        self
    ) -> list[CategorySalesResponse]:

        results = (
            self.report_repository
            .get_category_sales()
    )
        return [
            CategorySalesResponse(
                rank=index + 1,

                category_id=row.category_id,
                category_name=row.category_name,

                units_sold=row.units_sold,
                revenue=row.revenue,
                order_count=row.order_count
            )
            for index, row in enumerate(results)
        ]
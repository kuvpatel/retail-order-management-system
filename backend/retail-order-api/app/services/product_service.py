from app.repositories.interfaces.i_product_repository import (
    IProductRepository
)

from app.schemas.product_response import (
    ProductResponse
)

from app.services.interfaces.i_product_service import (
    IProductService
)


class ProductService(IProductService):

    def __init__(
        self,
        product_repository: IProductRepository
    ):
        self.product_repository = (
            product_repository
        )

    def _map_product(
        self,
        product
    ) -> ProductResponse:

        return ProductResponse(
            product_id=product.product_id,
            product_name=product.product_name,
            category_id=product.category_id,
            category_name=product.category.category_name,
            price=product.price
        )

    def get_all_products(
        self
    ) -> list[ProductResponse]:

        products = (
            self.product_repository.get_all()
        )

        return [
            self._map_product(product)
            for product in products
        ]

    def get_products_by_category(
        self,
        category_id: int
    ) -> list[ProductResponse]:

        products = (
            self.product_repository.get_by_category(
                category_id
            )
        )

        return [
            self._map_product(product)
            for product in products
        ]
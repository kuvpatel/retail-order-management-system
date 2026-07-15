from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload

from app.models.product import Product
from app.repositories.interfaces.i_product_repository import IProductRepository
    
class ProductRepository(IProductRepository):

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def get_all(self) -> list[Product]:

        return (
            self.db.query(Product)
            .options(
                joinedload(Product.category)
            )
            .order_by(Product.product_name)
            .all()
        )

    def get_by_category(
        self,
        category_id: int
    ) -> list[Product]:

        return (
            self.db.query(Product)
            .options(
                joinedload(Product.category)
            )
            .filter(
                Product.category_id == category_id
            )
            .order_by(Product.product_name)
            .all()
        )
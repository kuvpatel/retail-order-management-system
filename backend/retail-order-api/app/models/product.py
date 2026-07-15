from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Numeric,
    ForeignKey,
    func
)

from sqlalchemy.orm import relationship
from app.database import Base

class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, nullable=False)

    category_id = Column(Integer, ForeignKey("categories.category_id"))
    price = Column(Numeric(10, 2), nullable=False)

    category = relationship("Category")
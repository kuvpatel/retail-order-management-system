from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    func
)
from sqlalchemy.orm import relationship
from app.database import Base


class Customer(Base):

    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)

    first_name = Column(String(50), nullable=False)

    last_name = Column(String(50), nullable=False)

    email = Column(String(100), nullable=False)

    city = Column(String(50))

    country = Column(String(50))

    created_date = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    orders = relationship("Order", back_populates="customer")
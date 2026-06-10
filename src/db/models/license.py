from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from src.db.base import Base
from datetime import datetime

class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    license_key = Column(String, unique=True, index=True)
    expiration_date = Column(DateTime, default=datetime.utcnow)

    order = relationship("Order", back_populates="licenses")
    product = relationship("Product", back_populates="licenses")
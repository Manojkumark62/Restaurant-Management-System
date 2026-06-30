from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Numeric
from sqlalchemy.sql import func
from database import Base
from sqlalchemy.orm import relationship


class Order(Base):
    __tablename__="orders"

    order_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    customer_id=Column(Integer,ForeignKey("customers.customer_id",ondelete="CASCADE"),nullable=False)
    table_id=Column(Integer,ForeignKey("restaurant_tables.table_id",ondelete="RESTRICT"),nullable=False)
    restaurant_id=Column(Integer,ForeignKey("restaurants.restaurant_id",ondelete="CASCADE"),nullable=False)
    total_amount=Column(Numeric(10,2),nullable=False)
    order_status=Column(String(30),default="Pending")
    payment_status=Column(String(30),default="Pending")
    order_date=Column(DateTime(timezone=True),server_default=func.now())
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
    items = relationship("OrderItem", backref="order", cascade="all, delete-orphan")
from sqlalchemy import Column,Integer,ForeignKey,Numeric,DateTime
from sqlalchemy.sql import func
from database import Base


class OrderItem(Base):
    __tablename__="order_items"

    order_item_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    order_id=Column(Integer,ForeignKey("orders.order_id",ondelete="CASCADE"),nullable=False)
    menu_item_id=Column(Integer,ForeignKey("menu_items.menu_item_id",ondelete="RESTRICT"),nullable=False)
    quantity=Column(Integer,nullable=False)
    unit_price=Column(Numeric(10,2),nullable=False)
    total_price=Column(Numeric(10,2),nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
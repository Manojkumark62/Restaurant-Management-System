from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class KitchenOrder(Base):
    __tablename__="kitchen_orders"

    kitchen_order_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    order_id=Column(Integer,ForeignKey("orders.order_id",ondelete="CASCADE"),nullable=False,unique=True)
    kitchen_order_code=Column(String(50),unique=True,nullable=False)
    kitchen_status=Column(String(30),nullable=False,default="Pending")
    chef_notes=Column(String(255))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
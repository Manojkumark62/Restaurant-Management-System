from sqlalchemy import Column,Integer,String,Boolean,DateTime,ForeignKey,Numeric
from sqlalchemy.sql import func
from database import Base


class MenuItem(Base):
    __tablename__="menu_items"

    menu_item_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    category_id=Column(Integer,ForeignKey("categories.category_id",ondelete="CASCADE"),nullable=False)
    restaurant_id=Column(Integer,ForeignKey("restaurants.restaurant_id",ondelete="CASCADE"),nullable=False)
    item_name=Column(String(100),nullable=False)
    description=Column(String(255))
    price=Column(Numeric(10,2),nullable=False)
    image=Column(String(255))
    is_available=Column(Boolean,default=True)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class RestaurantTable(Base):
    __tablename__="restaurant_tables"

    table_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    restaurant_id=Column(Integer,ForeignKey("restaurants.restaurant_id",ondelete="CASCADE"),nullable=False)
    table_number=Column(Integer,nullable=False)
    capacity=Column(Integer,nullable=False)
    status=Column(String(20),nullable=False,default="Available")
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
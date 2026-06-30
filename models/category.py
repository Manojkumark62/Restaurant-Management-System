from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class Category(Base):
    __tablename__="categories"

    category_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    restaurant_id=Column(Integer,ForeignKey("restaurants.restaurant_id",ondelete="CASCADE"),nullable=False)
    category_name=Column(String(100),nullable=False)
    description=Column(String(255))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
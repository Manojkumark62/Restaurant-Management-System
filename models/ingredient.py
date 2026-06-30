from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Numeric
from sqlalchemy.sql import func
from database import Base


class Ingredient(Base):
    __tablename__="ingredients"

    ingredient_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    restaurant_id=Column(Integer,ForeignKey("restaurants.restaurant_id",ondelete="CASCADE"),nullable=False)
    ingredient_name=Column(String(100),nullable=False)
    unit=Column(String(20),nullable=False)
    unit_price=Column(Numeric(10,2),nullable=False)
    supplier_name=Column(String(100))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
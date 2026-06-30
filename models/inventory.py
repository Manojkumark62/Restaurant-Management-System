from sqlalchemy import Column,Integer,DateTime,ForeignKey,Numeric
from sqlalchemy.sql import func
from database import Base


class Inventory(Base):
    __tablename__="inventories"

    inventory_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    ingredient_id=Column(Integer,ForeignKey("ingredients.ingredient_id",ondelete="CASCADE"),nullable=False,unique=True)
    stock_quantity=Column(Numeric(10,2),nullable=False)
    minimum_stock=Column(Numeric(10,2),nullable=False)
    last_stock_in=Column(DateTime(timezone=True))
    last_stock_out=Column(DateTime(timezone=True))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
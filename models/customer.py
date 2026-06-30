from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class Customer(Base):
    __tablename__="customers"

    customer_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("users.user_id",ondelete="CASCADE"),nullable=False)
    address=Column(String(255),nullable=False)
    loyalty_points=Column(Integer,default=0)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class Restaurant(Base):
    __tablename__="restaurants"

    restaurant_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    manager_id=Column(Integer,ForeignKey("users.user_id",ondelete="RESTRICT"),nullable=False)
    restaurant_name=Column(String(100),nullable=False)
    address=Column(String(255),nullable=False)
    city=Column(String(50),nullable=False)
    state=Column(String(50),nullable=False)
    pincode=Column(String(10),nullable=False)
    phone_number=Column(String(15),nullable=False)
    email=Column(String(100),nullable=False,unique=True)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
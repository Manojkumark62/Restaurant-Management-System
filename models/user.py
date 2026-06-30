from sqlalchemy import Column,Integer,String,Boolean,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class User(Base):
    __tablename__="users"

    user_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    role_id=Column(Integer,ForeignKey("roles.role_id",ondelete="RESTRICT"),nullable=False)
    role = relationship("Role")
    first_name=Column(String(50),nullable=False)
    last_name=Column(String(50),nullable=False)
    email=Column(String(100),nullable=False,unique=True,index=True)
    password=Column(String(255),nullable=False)
    phone_number=Column(String(15),nullable=False,unique=True)
    is_active=Column(Boolean,default=True)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
from sqlalchemy import Column,Integer,String,DateTime
from sqlalchemy.sql import func
from database import Base


class Role(Base):
    __tablename__="roles"

    role_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    role_name=Column(String(30),nullable=False,unique=True)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
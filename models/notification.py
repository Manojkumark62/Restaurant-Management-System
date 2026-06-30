from sqlalchemy import Column,Integer,String,Boolean,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class Notification(Base):
    __tablename__="notifications"

    notification_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("users.user_id",ondelete="CASCADE"),nullable=False)
    order_id=Column(Integer,ForeignKey("orders.order_id",ondelete="SET NULL"),nullable=True)
    title=Column(String(100),nullable=False)
    message=Column(String(255),nullable=False)
    notification_type=Column(String(30),nullable=False)
    is_read=Column(Boolean,default=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
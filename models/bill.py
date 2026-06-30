from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Numeric
from sqlalchemy.sql import func
from database import Base


class Bill(Base):
    __tablename__="bills"

    bill_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    bill_number=Column(String(30),nullable=False,unique=True)
    order_id=Column(Integer,ForeignKey("orders.order_id",ondelete="CASCADE"),nullable=False,unique=True)
    subtotal=Column(Numeric(10,2),nullable=False)
    tax_amount=Column(Numeric(10,2),default=0.00)
    discount_amount=Column(Numeric(10,2),default=0.00)
    total_amount=Column(Numeric(10,2),nullable=False)
    payment_status=Column(String(30),default="Pending")
    payment_method=Column(String(30))
    billed_at=Column(DateTime(timezone=True),server_default=func.now())
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class AuditLog(Base):
    __tablename__="audit_logs"

    audit_log_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("users.user_id",ondelete="CASCADE"),nullable=False)
    module=Column(String(50),nullable=False)
    activity=Column(String(100),nullable=False)
    description=Column(String(255),nullable=False)
    ip_address=Column(String(50))
    created_at=Column(DateTime(timezone=True),server_default=func.now())
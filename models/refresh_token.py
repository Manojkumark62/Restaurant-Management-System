from sqlalchemy import Column,Integer,String,Boolean,DateTime,ForeignKey
from sqlalchemy.sql import func
from database import Base


class RefreshToken(Base):
    __tablename__="refresh_tokens"

    token_id=Column(Integer,primary_key=True,index=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("users.user_id",ondelete="CASCADE"),nullable=False)
    refresh_token=Column(String(500),nullable=False,unique=True)
    expires_at=Column(DateTime(timezone=True),nullable=False)
    is_revoked=Column(Boolean,default=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
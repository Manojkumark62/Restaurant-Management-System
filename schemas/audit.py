from datetime import datetime
from pydantic import BaseModel,Field,ConfigDict


class CreateAuditLogRequest(BaseModel):
    user_id:int
    module:str=Field(...,min_length=2,max_length=50)
    activity:str=Field(...,min_length=2,max_length=100)
    description:str=Field(...,min_length=3,max_length=255)
    ip_address:str|None=None


class AuditLogResponse(BaseModel):
    audit_log_id:int
    user_id:int
    module:str
    activity:str
    description:str
    ip_address:str|None=None
    created_at:datetime

    model_config=ConfigDict(from_attributes=True)


class AuditLogListResponse(BaseModel):
    audit_logs:list[AuditLogResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
from pydantic import BaseModel,Field,ConfigDict


class CreateNotificationRequest(BaseModel):
    user_id:int
    order_id:int|None=None
    title:str=Field(...,min_length=3,max_length=100)
    message:str=Field(...,min_length=3,max_length=255)
    notification_type:str=Field(...,min_length=3,max_length=30)


class UpdateNotificationRequest(BaseModel):
    is_read:bool


class NotificationResponse(BaseModel):
    notification_id:int
    user_id:int
    order_id:int|None=None
    title:str
    message:str
    notification_type:str
    is_read:bool

    model_config=ConfigDict(from_attributes=True)


class NotificationListResponse(BaseModel):
    notifications:list[NotificationResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
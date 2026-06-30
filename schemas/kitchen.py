from pydantic import BaseModel,Field,ConfigDict


class UpdateKitchenStatusRequest(BaseModel):
    kitchen_status:str=Field(...,min_length=3,max_length=30)
    chef_notes:str|None=None


class CreateKitchenOrderRequest(BaseModel):
    order_id:int


class KitchenOrderResponse(BaseModel):
    kitchen_order_id:int
    order_id:int
    kitchen_order_code:str|None=None
    kitchen_status:str
    chef_notes:str|None=None

    model_config=ConfigDict(from_attributes=True)


class KitchenOrderListResponse(BaseModel):
    kitchen_orders:list[KitchenOrderResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
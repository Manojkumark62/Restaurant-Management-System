from pydantic import BaseModel,Field,ConfigDict
from decimal import Decimal


class OrderItemRequest(BaseModel):
    menu_item_id:int
    quantity:int=Field(...,gt=0)


class CreateOrderRequest(BaseModel):
    customer_id:int
    table_id:int
    restaurant_id:int
    items:list[OrderItemRequest]


class UpdateOrderRequest(BaseModel):
    order_status:str=Field(...,min_length=3,max_length=30)


class OrderItemResponse(BaseModel):
    order_item_id:int
    menu_item_id:int
    quantity:int
    unit_price:Decimal
    total_price:Decimal

    model_config=ConfigDict(from_attributes=True)


class OrderResponse(BaseModel):
    order_id:int
    customer_id:int
    table_id:int
    restaurant_id:int
    total_amount:Decimal
    order_status:str
    payment_status:str
    items:list[OrderItemResponse]

    model_config=ConfigDict(from_attributes=True)


class OrderHistoryResponse(BaseModel):
    orders:list[OrderResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
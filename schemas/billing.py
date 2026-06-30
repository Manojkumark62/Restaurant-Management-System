from pydantic import BaseModel,Field,ConfigDict
from decimal import Decimal


class GenerateBillRequest(BaseModel):
    order_id:int


class ApplyTaxRequest(BaseModel):
    tax_amount:Decimal=Field(...,ge=0)


class ApplyDiscountRequest(BaseModel):
    discount_amount:Decimal=Field(...,ge=0)


class UpdatePaymentStatusRequest(BaseModel):
    payment_status:str=Field(...,min_length=4,max_length=30)
    payment_method:str=Field(...,min_length=3,max_length=30)


class BillResponse(BaseModel):
    bill_id:int
    bill_number:str
    order_id:int
    subtotal:Decimal
    tax_amount:Decimal
    discount_amount:Decimal
    total_amount:Decimal
    payment_status:str
    payment_method:str|None=None

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
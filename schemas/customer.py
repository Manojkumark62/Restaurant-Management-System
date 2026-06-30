from pydantic import BaseModel,Field,ConfigDict


class CreateCustomerRequest(BaseModel):
    user_id:int
    address:str=Field(...,min_length=5,max_length=255)
    loyalty_points:int=0


class CustomerResponse(BaseModel):
    customer_id:int
    user_id:int
    address:str
    loyalty_points:int

    model_config=ConfigDict(from_attributes=True)


class CustomerListResponse(BaseModel):
    customers:list[CustomerResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)

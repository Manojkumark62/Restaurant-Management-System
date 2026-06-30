from pydantic import BaseModel,Field,ConfigDict


class CreateTableRequest(BaseModel):
    restaurant_id:int
    table_number:int=Field(...,gt=0)
    capacity:int=Field(...,gt=0)


class UpdateTableRequest(BaseModel):
    table_number:int=Field(...,gt=0)
    capacity:int=Field(...,gt=0)
    status:str=Field(...,min_length=3,max_length=20)


class ReserveTableRequest(BaseModel):
    customer_id:int


class TableResponse(BaseModel):
    table_id:int
    restaurant_id:int
    table_number:int
    capacity:int
    status:str

    model_config=ConfigDict(from_attributes=True)


class TableListResponse(BaseModel):
    tables:list[TableResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
from pydantic import BaseModel,Field,ConfigDict
from decimal import Decimal


class CreateIngredientRequest(BaseModel):
    restaurant_id:int
    ingredient_name:str=Field(...,min_length=2,max_length=100)
    unit:str=Field(...,min_length=1,max_length=20)
    unit_price:Decimal=Field(...,gt=0)
    supplier_name:str|None=None


class UpdateIngredientRequest(BaseModel):
    ingredient_name:str=Field(...,min_length=2,max_length=100)
    unit:str=Field(...,min_length=1,max_length=20)
    unit_price:Decimal=Field(...,gt=0)
    supplier_name:str|None=None


class StockRequest(BaseModel):
    quantity:Decimal=Field(...,gt=0)


class IngredientResponse(BaseModel):
    ingredient_id:int
    restaurant_id:int
    ingredient_name:str
    unit:str
    unit_price:Decimal
    supplier_name:str|None=None

    model_config=ConfigDict(from_attributes=True)


class InventoryResponse(BaseModel):
    inventory_id:int
    ingredient_id:int
    stock_quantity:Decimal
    minimum_stock:Decimal

    model_config=ConfigDict(from_attributes=True)


class LowStockResponse(BaseModel):
    inventory:list[InventoryResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
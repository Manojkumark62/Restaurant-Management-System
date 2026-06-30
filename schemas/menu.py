from pydantic import BaseModel,Field,ConfigDict
from decimal import Decimal


class CreateCategoryRequest(BaseModel):
    restaurant_id:int
    category_name:str=Field(...,min_length=3,max_length=100)
    description:str|None=None


class UpdateCategoryRequest(BaseModel):
    category_name:str=Field(...,min_length=3,max_length=100)
    description:str|None=None


class CategoryResponse(BaseModel):
    category_id:int
    restaurant_id:int
    category_name:str
    description:str|None=None

    model_config=ConfigDict(from_attributes=True)


class CreateMenuItemRequest(BaseModel):
    category_id:int
    restaurant_id:int
    item_name:str=Field(...,min_length=2,max_length=100)
    description:str|None=None
    price:Decimal
    image:str|None=None
    is_available:bool=True


class UpdateMenuItemRequest(BaseModel):
    category_id:int
    restaurant_id:int
    item_name:str=Field(...,min_length=2,max_length=100)
    description:str|None=None
    price:Decimal
    image:str|None=None
    is_available:bool


class MenuItemResponse(BaseModel):
    menu_item_id:int
    category_id:int
    restaurant_id:int
    item_name:str
    description:str|None=None
    price:Decimal
    image:str|None=None
    is_available:bool

    model_config=ConfigDict(from_attributes=True)


class MenuListResponse(BaseModel):
    menu_items:list[MenuItemResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
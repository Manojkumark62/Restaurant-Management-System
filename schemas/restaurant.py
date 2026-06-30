from pydantic import BaseModel,EmailStr,Field,ConfigDict


class CreateRestaurantRequest(BaseModel):
    manager_id:int
    restaurant_name:str=Field(...,min_length=3,max_length=100)
    address:str=Field(...,min_length=5,max_length=255)
    city:str=Field(...,min_length=2,max_length=50)
    state:str=Field(...,min_length=2,max_length=50)
    pincode:str=Field(...,min_length=4,max_length=10)
    phone_number:str=Field(...,min_length=10,max_length=15)
    email:EmailStr


class UpdateRestaurantRequest(BaseModel):
    manager_id:int
    restaurant_name:str=Field(...,min_length=3,max_length=100)
    address:str=Field(...,min_length=5,max_length=255)
    city:str=Field(...,min_length=2,max_length=50)
    state:str=Field(...,min_length=2,max_length=50)
    pincode:str=Field(...,min_length=4,max_length=10)
    phone_number:str=Field(...,min_length=10,max_length=15)
    email:EmailStr


class RestaurantResponse(BaseModel):
    restaurant_id:int
    manager_id:int
    restaurant_name:str
    address:str
    city:str
    state:str
    pincode:str
    phone_number:str
    email:str

    model_config=ConfigDict(from_attributes=True)


class RestaurantListResponse(BaseModel):
    restaurants:list[RestaurantResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
from pydantic import BaseModel,EmailStr,Field,ConfigDict


class RegisterRequest(BaseModel):
    first_name:str=Field(...,min_length=2,max_length=50)
    last_name:str=Field(...,min_length=2,max_length=50)
    email:EmailStr
    password:str=Field(...,min_length=6,max_length=100)
    phone_number:str=Field(...,min_length=10,max_length=15)
    role_id:int


class LoginRequest(BaseModel):
    email:EmailStr
    password:str


class LoginResponse(BaseModel):
    access_token:str
    refresh_token:str
    token_type:str="Bearer"

    model_config=ConfigDict(from_attributes=True)


class RefreshTokenRequest(BaseModel):
    refresh_token:str


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
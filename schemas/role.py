from pydantic import BaseModel,Field,ConfigDict


class CreateRoleRequest(BaseModel):
    role_name:str=Field(...,min_length=3,max_length=30)


class UpdateRoleRequest(BaseModel):
    role_name:str=Field(...,min_length=3,max_length=30)


class RoleResponse(BaseModel):
    role_id:int
    role_name:str

    model_config=ConfigDict(from_attributes=True)


class RoleListResponse(BaseModel):
    roles:list[RoleResponse]

    model_config=ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message:str

    model_config=ConfigDict(from_attributes=True)
from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.role import Role
from schemas.role import CreateRoleRequest,UpdateRoleRequest,RoleResponse,RoleListResponse,MessageResponse


# ---------------- CREATE ROLE ----------------

def create_role(db:Session,request:CreateRoleRequest)->RoleResponse:

    existing_role=db.query(Role).filter(Role.role_name==request.role_name).first()

    if existing_role:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role already exists"
        )

    role=Role(
        role_name=request.role_name,
    )

    db.add(role)
    db.commit()
    db.refresh(role)

    return RoleResponse.model_validate(role)


# ---------------- UPDATE ROLE ----------------

def update_role(db:Session,role_id:int,request:UpdateRoleRequest)->RoleResponse:

    role=db.query(Role).filter(Role.role_id==role_id).first()

    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    role.role_name=request.role_name

    db.commit()
    db.refresh(role)

    return RoleResponse.model_validate(role)


# ---------------- DELETE ROLE ----------------

def delete_role(db:Session,role_id:int)->MessageResponse:

    role=db.query(Role).filter(Role.role_id==role_id).first()

    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    db.delete(role)
    db.commit()

    return MessageResponse(message="Role deleted successfully")


# ---------------- GET ROLE ----------------

def get_role(db:Session,role_id:int)->RoleResponse:

    role=db.query(Role).filter(Role.role_id==role_id).first()

    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return RoleResponse.model_validate(role)


# ---------------- GET ALL ROLES ----------------

def get_all_roles(db:Session)->RoleListResponse:

    roles=db.query(Role).all()

    return RoleListResponse(
        roles=[RoleResponse.model_validate(r) for r in roles]
    )
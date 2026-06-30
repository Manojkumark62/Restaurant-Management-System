from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.role import CreateRoleRequest,UpdateRoleRequest,RoleResponse,RoleListResponse,MessageResponse
from services.role import create_role,update_role,delete_role,get_role,get_all_roles
from services.audit import create_audit_log
from dependencies.roles import role_required

router=APIRouter(prefix="/role",tags=["Role Management"])


# ---------------- CREATE ROLE ----------------

@router.post("/",response_model=RoleResponse)
def create_role_api(
    request:CreateRoleRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    role = create_role(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Role",
        activity="CreateRole",
        description=f"Created role {role.role_name if hasattr(role,'role_name') else role.role_id}",
        ip_address=None,
    )
    return role


# ---------------- UPDATE ROLE ----------------

@router.put("/{role_id}",response_model=RoleResponse)
def update_role_api(
    role_id:int,
    request:UpdateRoleRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    r = update_role(db,role_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Role",
        activity="UpdateRole",
        description=f"Updated role {role_id}",
        ip_address=None,
    )
    return r


# ---------------- DELETE ROLE ----------------

@router.delete("/{role_id}",response_model=MessageResponse)
def delete_role_api(
    role_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    resp = delete_role(db,role_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Role",
        activity="DeleteRole",
        description=f"Deleted role {role_id}",
        ip_address=None,
    )
    return resp


# ---------------- GET SINGLE ROLE ----------------

@router.get("/{role_id}",response_model=RoleResponse)
def get_role_api(
    role_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    r = get_role(db,role_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Role",
        activity="ViewRole",
        description=f"Viewed role {role_id}",
        ip_address=None,
    )
    return r


# ---------------- GET ALL ROLES ----------------

@router.get("/",response_model=RoleListResponse)
def get_all_roles_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    roles = get_all_roles(db)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Role",
        activity="ListRoles",
        description="Viewed all roles",
        ip_address=None,
    )
    return roles
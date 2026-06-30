from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.table import CreateTableRequest,UpdateTableRequest,TableResponse,TableListResponse,MessageResponse,ReserveTableRequest
from services.table import create_table,update_table,delete_table,get_tables,reserve_table,free_table
from services.audit import create_audit_log
from dependencies.roles import role_required

router=APIRouter(prefix="/table",tags=["Table Management"])


# ---------------- CREATE TABLE ----------------

@router.post("/",response_model=TableResponse)
def create_table_api(
    request:CreateTableRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    t = create_table(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Table",
        activity="CreateTable",
        description=f"Created table {t.table_id if hasattr(t,'table_id') else 'unknown'}",
        ip_address=None,
    )
    return t


# ---------------- UPDATE TABLE ----------------

@router.put("/{table_id}",response_model=TableResponse)
def update_table_api(
    table_id:int,
    request:UpdateTableRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    t = update_table(db,table_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Table",
        activity="UpdateTable",
        description=f"Updated table {table_id}",
        ip_address=None,
    )
    return t


# ---------------- DELETE TABLE ----------------

@router.delete("/{table_id}",response_model=MessageResponse)
def delete_table_api(
    table_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    resp = delete_table(db,table_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Table",
        activity="DeleteTable",
        description=f"Deleted table {table_id}",
        ip_address=None,
    )
    return resp


# ---------------- GET TABLES ----------------

@router.get("/{restaurant_id}",response_model=TableListResponse)
def get_tables_api(
    restaurant_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer","Chef"))
):
    tables = get_tables(db,restaurant_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Table",
        activity="ViewTables",
        description=f"Viewed tables for restaurant {restaurant_id}",
        ip_address=None,
    )
    return tables


# ---------------- RESERVE TABLE ----------------

@router.put("/reserve/{table_id}",response_model=TableResponse)
def reserve_table_api(
    table_id:int,
    request:ReserveTableRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Customer","Waiter"))
):
    t = reserve_table(db,table_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Table",
        activity="ReserveTable",
        description=f"Reserved table {table_id}",
        ip_address=None,
    )
    return t


# ---------------- FREE TABLE ----------------

@router.put("/free/{table_id}",response_model=TableResponse)
def free_table_api(
    table_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    t = free_table(db,table_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Table",
        activity="FreeTable",
        description=f"Freed table {table_id}",
        ip_address=None,
    )
    return t
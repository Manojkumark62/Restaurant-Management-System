from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from services.audit import get_audit_log_by_id, get_billing_logs, get_login_logs, get_menu_logs, get_order_logs
from schemas.audit import (
    AuditLogResponse,
    AuditLogListResponse,
)
from dependencies.roles import role_required

router = APIRouter(prefix="/audit", tags=["Audit"])


@router.get("/login", response_model=AuditLogListResponse)
def login_logs(db: Session = Depends(get_db), current_user=Depends(role_required("Admin"))):
    return get_login_logs(db)


@router.get("/orders", response_model=AuditLogListResponse)
def order_logs(db: Session = Depends(get_db), current_user=Depends(role_required("Admin"))):
    return get_order_logs(db)


@router.get("/menu", response_model=AuditLogListResponse)
def menu_logs(db: Session = Depends(get_db), current_user=Depends(role_required("Admin"))):
    return get_menu_logs(db)


@router.get("/billing", response_model=AuditLogListResponse)
def billing_logs(db: Session = Depends(get_db), current_user=Depends(role_required("Admin"))):
    return get_billing_logs(db)


@router.get("/{log_id}", response_model=AuditLogResponse)
def get_log(
    log_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    return get_audit_log_by_id(log_id, db)
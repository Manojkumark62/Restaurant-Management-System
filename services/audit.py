from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.audit_log import AuditLog
from schemas.audit import (
    AuditLogResponse,
    AuditLogListResponse,
)


def get_login_logs(db: Session) -> AuditLogListResponse:
    logs = db.query(AuditLog).filter(AuditLog.activity == "Login").all()
    return AuditLogListResponse(audit_logs=logs)


def get_order_logs(db: Session) -> AuditLogListResponse:
    logs = db.query(AuditLog).filter(AuditLog.module == "Order").all()
    return AuditLogListResponse(audit_logs=logs)


def get_menu_logs(db: Session) -> AuditLogListResponse:
    logs = db.query(AuditLog).filter(AuditLog.module == "Menu").all()
    return AuditLogListResponse(audit_logs=logs)


def get_billing_logs(db: Session) -> AuditLogListResponse:
    logs = db.query(AuditLog).filter(AuditLog.module == "Billing").all()
    return AuditLogListResponse(audit_logs=logs)


def create_audit_log(db: Session, user_id: int, module: str, activity: str, description: str, ip_address: str | None = None) -> AuditLogResponse:
    log = AuditLog(
        user_id=user_id,
        module=module,
        activity=activity,
        description=description,
        ip_address=ip_address,
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return AuditLogResponse.model_validate(log)


def get_audit_log_by_id(log_id: int, db: Session) -> AuditLogResponse:
    log = db.query(AuditLog).filter(AuditLog.audit_log_id == log_id).first()
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Audit log not found"
        )
    return log

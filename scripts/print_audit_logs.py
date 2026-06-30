import json
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import settings
from models.audit_log import AuditLog

engine = create_engine(settings.DATABASE_URL, future=True)
SessionLocal = sessionmaker(bind=engine)
modules = ["Order", "Menu", "Billing"]
result = {}
with SessionLocal() as db:
    for m in modules:
        rows = db.query(AuditLog).filter(AuditLog.module == m).order_by(AuditLog.created_at.desc()).all()
        arr = []
        for r in rows:
            arr.append({
                "audit_log_id": r.audit_log_id,
                "user_id": r.user_id,
                "module": r.module,
                "activity": r.activity,
                "description": r.description,
                "ip_address": r.ip_address,
                "created_at": r.created_at.isoformat() if r.created_at else None,
            })
        result[m] = arr
print(json.dumps(result, indent=2))

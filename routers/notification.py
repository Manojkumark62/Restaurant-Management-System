from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.notification import CreateNotificationRequest,UpdateNotificationRequest,NotificationResponse,NotificationListResponse,MessageResponse
from services.notification import create_notification,mark_as_read,get_user_notifications,get_all_notifications,delete_notification
from dependencies.roles import role_required
from dependencies.auth import get_current_user
from services.audit import create_audit_log

router=APIRouter(prefix="/notification",tags=["Notification"])


# ---------------- CREATE NOTIFICATION ----------------

@router.post("/",response_model=NotificationResponse)
def create_notification_api(
    request:CreateNotificationRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    note = create_notification(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Notification",
        activity="CreateNotification",
        description=f"Created notification {note.notification_id if hasattr(note,'notification_id') else 'unknown'}",
        ip_address=None,
    )
    return note


# ---------------- MARK AS READ ----------------

@router.put("/read/{notification_id}",response_model=NotificationResponse)
def mark_as_read_api(
    notification_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    note = mark_as_read(db,notification_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Notification",
        activity="MarkAsRead",
        description=f"Marked notification {notification_id} as read",
        ip_address=None,
    )
    return note


# ---------------- USER NOTIFICATIONS ----------------

@router.get("/my",response_model=NotificationListResponse)
def get_my_notifications_api(
    db:Session=Depends(get_db),
    current_user=Depends(get_current_user)
):
    user_id=current_user.user_id
    notes = get_user_notifications(db,user_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Notification",
        activity="ViewNotifications",
        description=f"Viewed notifications for user {user_id}",
        ip_address=None,
    )
    return notes


# ---------------- ALL NOTIFICATIONS (ADMIN ONLY) ----------------

@router.get("/all",response_model=NotificationListResponse)
def get_all_notifications_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    notes = get_all_notifications(db)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Notification",
        activity="ViewAllNotifications",
        description="Viewed all notifications",
        ip_address=None,
    )
    return notes


# ---------------- DELETE NOTIFICATION ----------------

@router.delete("/{notification_id}",response_model=MessageResponse)
def delete_notification_api(
    notification_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    resp = delete_notification(db,notification_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Notification",
        activity="DeleteNotification",
        description=f"Deleted notification {notification_id}",
        ip_address=None,
    )
    return resp
from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.notification import Notification
from schemas.notification import CreateNotificationRequest,UpdateNotificationRequest,NotificationResponse,NotificationListResponse,MessageResponse


def create_notification(db:Session,request:CreateNotificationRequest)->NotificationResponse:

    notification=Notification(
        user_id=request.user_id,
        order_id=request.order_id,
        title=request.title,
        message=request.message,
        notification_type=request.notification_type,
        is_read=False
    )

    db.add(notification)
    db.commit()
    db.refresh(notification)

    return NotificationResponse.model_validate(notification)


def mark_as_read(db:Session,notification_id:int)->NotificationResponse:

    notification=db.query(Notification).filter(
        Notification.notification_id==notification_id
    ).first()

    if notification is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found"
        )

    notification.is_read=True

    db.commit()
    db.refresh(notification)

    return NotificationResponse.model_validate(notification)


def get_user_notifications(db:Session,user_id:int)->NotificationListResponse:

    notifications=db.query(Notification).filter(
        Notification.user_id==user_id
    ).order_by(Notification.notification_id.desc()).all()

    return NotificationListResponse(
        notifications=[NotificationResponse.model_validate(n) for n in notifications]
    )


def get_all_notifications(db:Session)->NotificationListResponse:

    notifications=db.query(Notification).order_by(
        Notification.notification_id.desc()
    ).all()

    return NotificationListResponse(
        notifications=[NotificationResponse.model_validate(n) for n in notifications]
    )


def delete_notification(db:Session,notification_id:int)->MessageResponse:

    notification=db.query(Notification).filter(
        Notification.notification_id==notification_id
    ).first()

    if notification is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found"
        )

    db.delete(notification)
    db.commit()

    return MessageResponse(message="Notification deleted successfully")
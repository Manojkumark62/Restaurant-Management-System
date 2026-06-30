from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.kitchen import KitchenOrderResponse,KitchenOrderListResponse,UpdateKitchenStatusRequest,MessageResponse
from services.kitchen import view_pending_orders,update_order_status,mark_ready_for_delivery,mark_completed
from services.audit import create_audit_log
from schemas.kitchen import CreateKitchenOrderRequest
from services.kitchen import create_kitchen_order
from dependencies.roles import role_required

router=APIRouter(prefix="/kitchen",tags=["Kitchen"])


@router.get("/pending-orders",response_model=KitchenOrderListResponse)
def pending_orders_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Chef"))
):
    pending = view_pending_orders(db)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Kitchen",
        activity="ViewPendingOrders",
        description="Viewed pending kitchen orders",
        ip_address=None,
    )
    return pending


@router.post("/",response_model=KitchenOrderResponse)
def create_kitchen_order_api(
    request:CreateKitchenOrderRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Chef"))
):
    ko = create_kitchen_order(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Kitchen",
        activity="CreateKitchenOrder",
        description=f"Created kitchen order {ko.kitchen_order_id if hasattr(ko,'kitchen_order_id') else 'unknown'}",
        ip_address=None,
    )
    return ko


@router.put("/update-status/{kitchen_order_id}",response_model=KitchenOrderResponse)
def update_status_api(
    kitchen_order_id:int,
    request:UpdateKitchenStatusRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Chef"))
):
    ko = update_order_status(db,kitchen_order_id,request.kitchen_status,request.chef_notes)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Kitchen",
        activity="UpdateKitchenStatus",
        description=f"Updated kitchen order {kitchen_order_id} status to {request.kitchen_status}",
        ip_address=None,
    )
    return ko


@router.put("/ready/{kitchen_order_id}",response_model=KitchenOrderResponse)
def ready_api(
    kitchen_order_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Chef"))
):
    ko = mark_ready_for_delivery(db,kitchen_order_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Kitchen",
        activity="MarkReady",
        description=f"Marked kitchen order {kitchen_order_id} ready",
        ip_address=None,
    )
    return ko


@router.put("/completed/{kitchen_order_id}",response_model=KitchenOrderResponse)
def completed_api(
    kitchen_order_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Chef"))
):
    ko = mark_completed(db,kitchen_order_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Kitchen",
        activity="MarkCompleted",
        description=f"Marked kitchen order {kitchen_order_id} completed",
        ip_address=None,
    )
    return ko
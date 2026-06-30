from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.order import CreateOrderRequest,UpdateOrderRequest,OrderResponse,OrderHistoryResponse,MessageResponse
from services.order import create_order,update_order,cancel_order,get_order,order_history
from services.audit import create_audit_log
from dependencies.roles import role_required
from dependencies.auth import get_current_user

router=APIRouter(prefix="/order",tags=["Order"])


# ---------------- CREATE ORDER ----------------

@router.post("/",response_model=OrderResponse)
def create_order_api(
    request:CreateOrderRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer"))
):
    order = create_order(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Order",
        activity="CreateOrder",
        description=f"Created order {order['order_id']} for customer {request.customer_id}",
        ip_address=None,
    )
    return order


# ---------------- UPDATE ORDER ----------------

@router.put("/{order_id}",response_model=OrderResponse)
def update_order_api(
    order_id:int,
    request:UpdateOrderRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Chef"))
):
    order = update_order(db,order_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Order",
        activity="UpdateOrder",
        description=f"Updated order {order_id} status to {request.order_status}",
        ip_address=None,
    )
    return order


# ---------------- CANCEL ORDER ----------------

@router.delete("/{order_id}",response_model=MessageResponse)
def cancel_order_api(
    order_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer"))
):
    response = cancel_order(db,order_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Order",
        activity="CancelOrder",
        description=f"Cancelled order {order_id}",
        ip_address=None,
    )
    return response


# ---------------- GET ORDER ----------------

@router.get("/{order_id}",response_model=OrderResponse)
def get_order_api(
    order_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer","Chef"))
):
    order = get_order(db,order_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Order",
        activity="ViewOrder",
        description=f"Viewed order {order_id}",
        ip_address=None,
    )
    return order


# ---------------- ORDER HISTORY ----------------

@router.get("/history/{customer_id}",response_model=OrderHistoryResponse)
def order_history_api(
    customer_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Customer"))
):
    history = order_history(db,customer_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Order",
        activity="OrderHistory",
        description=f"Viewed order history for customer {customer_id}",
        ip_address=None,
    )
    return history
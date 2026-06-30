from fastapi import HTTPException,status
from schemas.kitchen import CreateKitchenOrderRequest
from fastapi import status, HTTPException
from sqlalchemy.orm import Session
from models.kitchen_order import KitchenOrder
from models.order import Order
from schemas.kitchen import KitchenOrderResponse,KitchenOrderListResponse,MessageResponse


def view_pending_orders(db:Session)->KitchenOrderListResponse:

    orders=db.query(KitchenOrder).filter(KitchenOrder.kitchen_status=="Pending").all()

    return KitchenOrderListResponse(
        kitchen_orders=[KitchenOrderResponse.model_validate(o) for o in orders]
    ).model_dump()


def update_order_status(db:Session,kitchen_order_id:int,kitchen_status:str,chef_notes:str|None=None)->KitchenOrderResponse:

    kitchen_order=db.query(KitchenOrder).filter(
        KitchenOrder.kitchen_order_id==kitchen_order_id
    ).first()

    if kitchen_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kitchen order not found"
        )

    kitchen_order.kitchen_status=kitchen_status
    kitchen_order.chef_notes=chef_notes

    db.commit()
    db.refresh(kitchen_order)

    return KitchenOrderResponse.model_validate(kitchen_order).model_dump()


def mark_ready_for_delivery(db:Session,kitchen_order_id:int)->KitchenOrderResponse:

    kitchen_order=db.query(KitchenOrder).filter(
        KitchenOrder.kitchen_order_id==kitchen_order_id
    ).first()

    if kitchen_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kitchen order not found"
        )

    kitchen_order.kitchen_status="Ready"

    db.commit()
    db.refresh(kitchen_order)

    return KitchenOrderResponse.model_validate(kitchen_order).model_dump()


def mark_completed(db:Session,kitchen_order_id:int)->KitchenOrderResponse:

    kitchen_order=db.query(KitchenOrder).filter(
        KitchenOrder.kitchen_order_id==kitchen_order_id
    ).first()

    if kitchen_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Kitchen order not found"
        )

    kitchen_order.kitchen_status="Completed"

    db.commit()
    db.refresh(kitchen_order)

    return KitchenOrderResponse.model_validate(kitchen_order).model_dump()


def create_kitchen_order(db:Session,request:CreateKitchenOrderRequest)->KitchenOrderResponse:

    # Ensure referenced order exists
    order = db.query(Order).filter(Order.order_id==request.order_id).first()
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")

    # Prevent duplicate kitchen order for same order
    existing = db.query(KitchenOrder).filter(KitchenOrder.order_id==request.order_id).first()
    if existing is not None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Kitchen order already exists for this order")

    code = f"KO-{request.order_id}"
    kitchen_order = KitchenOrder(order_id=request.order_id, kitchen_status="Pending", kitchen_order_code=code)
    db.add(kitchen_order)
    db.commit()
    db.refresh(kitchen_order)

    return KitchenOrderResponse.model_validate(kitchen_order).model_dump()
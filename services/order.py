from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.order import Order
from models.order_item import OrderItem
from models.menu_item import MenuItem
from models.customer import Customer
from models.restaurant_table import RestaurantTable
from models.restaurant import Restaurant
from models.kitchen_order import KitchenOrder
from schemas.order import CreateOrderRequest,UpdateOrderRequest,OrderResponse,OrderHistoryResponse,MessageResponse


# ---------------- CREATE ORDER ----------------

def create_order(db:Session,request:CreateOrderRequest)->OrderResponse:

    total_amount=0

    # Validate foreign keys exist to avoid DB integrity errors
    customer = db.query(Customer).filter(Customer.customer_id == request.customer_id).first()
    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found"
        )

    table = db.query(RestaurantTable).filter(RestaurantTable.table_id == request.table_id).first()
    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found"
        )

    restaurant = db.query(Restaurant).filter(Restaurant.restaurant_id == request.restaurant_id).first()
    if restaurant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found"
        )

    # Optional: ensure table belongs to restaurant
    if table.restaurant_id != restaurant.restaurant_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Table does not belong to the specified restaurant"
        )

    order=Order(
        customer_id=request.customer_id,
        table_id=request.table_id,
        restaurant_id=request.restaurant_id,
        order_status="Pending",
        payment_status="Pending",
        total_amount=0
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    # create kitchen order entry linked to this order
    kitchen_code = f"KO-{order.order_id}"
    kitchen_order = KitchenOrder(
        order_id=order.order_id,
        kitchen_status="Pending",
        kitchen_order_code=kitchen_code
    )
    db.add(kitchen_order)
    db.commit()
    db.refresh(kitchen_order)

    for item in request.items:

        menu_item=db.query(MenuItem).filter(MenuItem.menu_item_id==item.menu_item_id).first()

        if menu_item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Menu item {item.menu_item_id} not found"
            )

        item_total=menu_item.price * item.quantity
        total_amount+=item_total

        order_item=OrderItem(
            order_id=order.order_id,
            menu_item_id=item.menu_item_id,
            quantity=item.quantity,
            unit_price=menu_item.price,
            total_price=item_total
        )

        db.add(order_item)

    order.total_amount=total_amount

    db.commit()
    db.refresh(order)

    return OrderResponse.model_validate(order).model_dump()


# ---------------- UPDATE ORDER ----------------

def update_order(db:Session,order_id:int,request:UpdateOrderRequest)->OrderResponse:

    order=db.query(Order).filter(Order.order_id==order_id).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    order.order_status=request.order_status

    db.commit()
    db.refresh(order)

    return OrderResponse.model_validate(order).model_dump()


# ---------------- CANCEL ORDER ----------------

def cancel_order(db:Session,order_id:int)->MessageResponse:

    order=db.query(Order).filter(Order.order_id==order_id).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    if order.order_status=="Completed":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot cancel completed order"
        )

    order.order_status="Cancelled"

    db.commit()

    return MessageResponse(message="Order cancelled successfully")


# ---------------- GET ORDER ----------------

def get_order(db:Session,order_id:int)->OrderResponse:

    order=db.query(Order).filter(Order.order_id==order_id).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return OrderResponse.model_validate(order).model_dump()


# ---------------- ORDER HISTORY ----------------

def order_history(db:Session,customer_id:int)->OrderHistoryResponse:

    orders=db.query(Order).filter(Order.customer_id==customer_id).all()

    return OrderHistoryResponse(
        orders=[OrderResponse.model_validate(o) for o in orders]
    ).model_dump()
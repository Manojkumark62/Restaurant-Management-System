from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy import func
from models.order import Order
from models.order_item import OrderItem
from models.menu_item import MenuItem
from models.bill import Bill
from schemas.report import DailySalesResponse,RevenueReportResponse,TopSellingItemResponse,OrderStatisticsResponse


# ---------------- DAILY SALES REPORT ----------------

def daily_sales_report(db:Session,date):

    total_orders=db.query(func.count(Order.order_id)).filter(
        func.date(Order.created_at)==date
    ).scalar()

    total_sales=db.query(func.sum(Order.total_amount)).filter(
        func.date(Order.created_at)==date
    ).scalar() or 0

    return DailySalesResponse(
        date=date,
        total_orders=total_orders,
        total_sales=total_sales
    )


# ---------------- REVENUE REPORT ----------------

def revenue_report(db:Session):

    total_revenue=db.query(func.sum(Bill.total_amount)).filter(
        Bill.payment_status=="Paid"
    ).scalar() or 0

    pending_revenue=db.query(func.sum(Bill.total_amount)).filter(
        Bill.payment_status=="Pending"
    ).scalar() or 0

    return RevenueReportResponse(
        total_revenue=total_revenue,
        pending_revenue=pending_revenue
    )


# ---------------- TOP SELLING ITEMS ----------------

def top_selling_items(db:Session,limit:int=5):
    result=db.query(
        MenuItem.menu_item_id,
        MenuItem.item_name,
        func.sum(OrderItem.quantity).label("quantity_sold")
    ).join(OrderItem,MenuItem.menu_item_id==OrderItem.menu_item_id)\
     .group_by(MenuItem.menu_item_id)\
     .order_by(func.sum(OrderItem.quantity).desc())\
     .limit(limit)\
     .all()

    items = [
        {
            "menu_item_id": r.menu_item_id,
            "item_name": r.item_name,
            "quantity_sold": int(r.quantity_sold)
        }
        for r in result
    ]

    return items


# ---------------- ORDER STATISTICS ----------------

def order_statistics(db:Session):

    total_orders=db.query(func.count(Order.order_id)).scalar()

    pending=db.query(func.count(Order.order_id)).filter(
        Order.order_status=="Pending"
    ).scalar()

    completed=db.query(func.count(Order.order_id)).filter(
        Order.order_status=="Completed"
    ).scalar()

    cancelled=db.query(func.count(Order.order_id)).filter(
        Order.order_status=="Cancelled"
    ).scalar()

    return OrderStatisticsResponse(
        total_orders=total_orders,
        pending_orders=pending,
        completed_orders=completed,
        cancelled_orders=cancelled
    )
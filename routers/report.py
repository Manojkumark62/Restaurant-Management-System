from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from datetime import date
from database import get_db
from services.report import daily_sales_report,revenue_report,top_selling_items,order_statistics
from schemas.report import DailySalesResponse,RevenueReportResponse,TopSellingItemResponse,OrderStatisticsResponse
from dependencies.roles import role_required

router=APIRouter(prefix="/report",tags=["Report"])


# ---------------- DAILY SALES REPORT ----------------

@router.get("/daily-sales/{report_date}",response_model=DailySalesResponse)
def daily_sales_api(
    report_date:date,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    return daily_sales_report(db,report_date)


# ---------------- REVENUE REPORT ----------------

@router.get("/revenue",response_model=RevenueReportResponse)
def revenue_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    return revenue_report(db)


# ---------------- TOP SELLING ITEMS ----------------

@router.get("/top-selling",response_model=list[TopSellingItemResponse])
def top_selling_api(
    limit:int=5,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    return top_selling_items(db,limit)


# ---------------- ORDER STATISTICS ----------------

@router.get("/order-stats",response_model=OrderStatisticsResponse)
def order_stats_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    return order_statistics(db)
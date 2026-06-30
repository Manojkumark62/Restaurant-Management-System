from pydantic import BaseModel,ConfigDict
from decimal import Decimal


class DailySalesResponse(BaseModel):
    total_orders:int
    total_sales:Decimal

    model_config=ConfigDict(from_attributes=True)


class TopSellingItemResponse(BaseModel):
    menu_item_id:int
    item_name:str
    quantity_sold:int

    model_config=ConfigDict(from_attributes=True)


class RevenueReportResponse(BaseModel):
    total_revenue:Decimal

    model_config=ConfigDict(from_attributes=True)


class OrderStatisticsResponse(BaseModel):
    total_orders:int
    completed_orders:int
    pending_orders:int
    cancelled_orders:int

    model_config=ConfigDict(from_attributes=True)
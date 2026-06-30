from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.restaurant_table import RestaurantTable
from models.order import Order
from schemas.table import CreateTableRequest,UpdateTableRequest,TableResponse,TableListResponse,MessageResponse,ReserveTableRequest


# ---------------- CREATE TABLE ----------------

def create_table(db:Session,request:CreateTableRequest)->TableResponse:

    table=RestaurantTable(
        restaurant_id=request.restaurant_id,
        table_number=request.table_number,
        capacity=request.capacity,
        status="Available"
    )

    db.add(table)
    db.commit()
    db.refresh(table)

    return TableResponse.model_validate(table)


# ---------------- UPDATE TABLE ----------------

def update_table(db:Session,table_id:int,request:UpdateTableRequest)->TableResponse:

    table=db.query(RestaurantTable).filter(RestaurantTable.table_id==table_id).first()

    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found"
        )

    table.table_number=request.table_number
    table.capacity=request.capacity
    table.status=request.status

    db.commit()
    db.refresh(table)

    return TableResponse.model_validate(table)


# ---------------- DELETE TABLE ----------------

def delete_table(db:Session,table_id:int)->MessageResponse:

    table=db.query(RestaurantTable).filter(RestaurantTable.table_id==table_id).first()

    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found"
        )

    db.delete(table)
    db.commit()

    return MessageResponse(message="Table deleted successfully")


# ---------------- GET TABLES ----------------

def get_tables(db:Session,restaurant_id:int)->TableListResponse:

    tables=db.query(RestaurantTable).filter(
        RestaurantTable.restaurant_id==restaurant_id
    ).all()

    return TableListResponse(
        tables=[TableResponse.model_validate(t) for t in tables]
    )


# ---------------- RESERVE TABLE ----------------

def reserve_table(db:Session,table_id:int,request:ReserveTableRequest)->TableResponse:

    table=db.query(RestaurantTable).filter(RestaurantTable.table_id==table_id).first()

    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found"
        )

    if table.status != "Available":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Table is not available"
        )

    table.status="Reserved"
    table.reserved_by=request.customer_id

    db.commit()
    db.refresh(table)

    return TableResponse.model_validate(table)


# ---------------- FREE TABLE ----------------

def free_table(db:Session,table_id:int)->TableResponse:

    table=db.query(RestaurantTable).filter(RestaurantTable.table_id==table_id).first()

    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Table not found"
        )

    table.status="Available"
    table.reserved_by=None

    db.commit()
    db.refresh(table)

    return TableResponse.model_validate(table)
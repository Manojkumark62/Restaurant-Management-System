from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.order import Order
from models.bill import Bill
from schemas.billing import BillResponse


def generate_bill(db:Session,order_id:int)->BillResponse:

    order=db.query(Order).filter(Order.order_id==order_id).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    existing_bill=db.query(Bill).filter(Bill.order_id==order_id).first()

    if existing_bill:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bill already generated"
        )

    bill=Bill(
        bill_number=f"BILL-{order.order_id}",
        order_id=order.order_id,
        subtotal=order.total_amount,
        tax_amount=0,
        discount_amount=0,
        total_amount=order.total_amount,
        payment_status="Pending",
        payment_method=None
    )

    db.add(bill)
    db.commit()
    db.refresh(bill)

    return BillResponse.model_validate(bill)


def apply_tax(db:Session,bill_id:int,tax_amount:float)->BillResponse:

    bill=db.query(Bill).filter(Bill.bill_id==bill_id).first()

    if bill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found"
        )

    bill.tax_amount=tax_amount
    bill.total_amount=bill.subtotal+bill.tax_amount-bill.discount_amount

    db.commit()
    db.refresh(bill)

    return BillResponse.model_validate(bill)


def apply_discount(db:Session,bill_id:int,discount_amount:float)->BillResponse:

    bill=db.query(Bill).filter(Bill.bill_id==bill_id).first()

    if bill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found"
        )

    bill.discount_amount=discount_amount
    bill.total_amount=bill.subtotal+bill.tax_amount-bill.discount_amount

    db.commit()
    db.refresh(bill)

    return BillResponse.model_validate(bill)


def update_payment_status(db:Session,bill_id:int,payment_status:str,payment_method:str)->BillResponse:

    bill=db.query(Bill).filter(Bill.bill_id==bill_id).first()

    if bill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bill not found"
        )

    bill.payment_status=payment_status
    bill.payment_method=payment_method

    db.commit()
    db.refresh(bill)

    return BillResponse.model_validate(bill)
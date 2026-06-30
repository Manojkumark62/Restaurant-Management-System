from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.billing import GenerateBillRequest,ApplyTaxRequest,ApplyDiscountRequest,UpdatePaymentStatusRequest,BillResponse
from services.billing import generate_bill,apply_tax,apply_discount,update_payment_status
from services.audit import create_audit_log
from dependencies.roles import role_required

router=APIRouter(prefix="/billing",tags=["Billing"])


@router.post("/generate-bill",response_model=BillResponse)
def generate_bill_api(
    request:GenerateBillRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter"))
):
    bill = generate_bill(db,request.order_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Billing",
        activity="GenerateBill",
        description=f"Generated bill {bill.bill_number} for order {request.order_id}",
        ip_address=None,
    )
    return bill


@router.put("/{bill_id}/apply-tax",response_model=BillResponse)
def apply_tax_api(
    bill_id:int,
    request:ApplyTaxRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter"))
):
    bill = apply_tax(db,bill_id,request.tax_amount)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Billing",
        activity="ApplyTax",
        description=f"Applied tax {request.tax_amount} to bill {bill_id}",
        ip_address=None,
    )
    return bill


@router.put("/{bill_id}/apply-discount",response_model=BillResponse)
def apply_discount_api(
    bill_id:int,
    request:ApplyDiscountRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter"))
):
    bill = apply_discount(db,bill_id,request.discount_amount)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Billing",
        activity="ApplyDiscount",
        description=f"Applied discount {request.discount_amount} to bill {bill_id}",
        ip_address=None,
    )
    return bill


@router.put("/{bill_id}/payment-status",response_model=BillResponse)
def update_payment_status_api(
    bill_id:int,
    request:UpdatePaymentStatusRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter"))
):
    bill = update_payment_status(db,bill_id,request.payment_status,request.payment_method)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Billing",
        activity="UpdatePaymentStatus",
        description=f"Updated payment status to {request.payment_status} for bill {bill_id}",
        ip_address=None,
    )
    return bill
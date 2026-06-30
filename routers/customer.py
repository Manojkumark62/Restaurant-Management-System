from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.customer import CreateCustomerRequest, CustomerResponse, CustomerListResponse
from services.customer import create_customer, get_customer, get_all_customers
from services.audit import create_audit_log
from dependencies.roles import role_required

router = APIRouter(prefix="/customer", tags=["Customer"])


@router.post("/", response_model=CustomerResponse)
def create_customer_api(
    request: CreateCustomerRequest,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("Admin", "Manager")),
):
    customer = create_customer(db, request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Customer",
        activity="CreateCustomer",
        description=f"Created customer {customer.customer_id}",
        ip_address=None,
    )
    return customer


@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer_api(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("Admin", "Manager", "Customer")),
):
    customer = get_customer(db, customer_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Customer",
        activity="ViewCustomer",
        description=f"Viewed customer {customer_id}",
        ip_address=None,
    )
    return customer


@router.get("/", response_model=CustomerListResponse)
def get_all_customers_api(
    db: Session = Depends(get_db),
    current_user=Depends(role_required("Admin", "Manager")),
):
    customers = get_all_customers(db)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Customer",
        activity="ListCustomers",
        description="Viewed customer list",
        ip_address=None,
    )
    return customers

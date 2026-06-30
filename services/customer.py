from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models.customer import Customer
from models.user import User
from schemas.customer import CreateCustomerRequest, CustomerResponse, CustomerListResponse, MessageResponse


def create_customer(db: Session, request: CreateCustomerRequest) -> CustomerResponse:
    # verify user exists
    user = db.query(User).filter(User.user_id == request.user_id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # prevent duplicate customer for same user
    existing = db.query(Customer).filter(Customer.user_id == request.user_id).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Customer already exists for this user")

    customer = Customer(
        user_id=request.user_id,
        address=request.address,
        loyalty_points=request.loyalty_points,
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)

    return CustomerResponse.model_validate(customer)


def get_customer(db: Session, customer_id: int) -> CustomerResponse:
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if customer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return CustomerResponse.model_validate(customer)


def get_all_customers(db: Session) -> CustomerListResponse:
    customers = db.query(Customer).all()
    return CustomerListResponse(customers=[CustomerResponse.model_validate(c) for c in customers])

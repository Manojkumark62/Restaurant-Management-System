from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.restaurant import Restaurant
from models.user import User
from schemas.restaurant import CreateRestaurantRequest,UpdateRestaurantRequest,RestaurantResponse,RestaurantListResponse,MessageResponse


# ---------------- CREATE RESTAURANT ----------------

def create_restaurant(db:Session,request:CreateRestaurantRequest)->RestaurantResponse:

    manager=db.query(User).filter(User.user_id==request.manager_id).first()

    if manager is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Manager not found"
        )

    restaurant=Restaurant(
        restaurant_name=request.restaurant_name,
        address=request.address,
        city=request.city,
        state=request.state,
        pincode=request.pincode,
        phone_number=request.phone_number,
        email=request.email,
        manager_id=request.manager_id,
    )

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    return RestaurantResponse.model_validate(restaurant)


# ---------------- UPDATE RESTAURANT ----------------

def update_restaurant(db:Session,restaurant_id:int,request:UpdateRestaurantRequest)->RestaurantResponse:

    restaurant=db.query(Restaurant).filter(Restaurant.restaurant_id==restaurant_id).first()

    if restaurant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found"
        )

    restaurant.restaurant_name=request.restaurant_name
    restaurant.address=request.address
    restaurant.phone_number=request.phone_number
    restaurant.email=request.email
    restaurant.manager_id=request.manager_id

    db.commit()
    db.refresh(restaurant)

    return RestaurantResponse.model_validate(restaurant)


# ---------------- DELETE RESTAURANT ----------------

def delete_restaurant(db:Session,restaurant_id:int)->MessageResponse:

    restaurant=db.query(Restaurant).filter(Restaurant.restaurant_id==restaurant_id).first()

    if restaurant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found"
        )

    db.delete(restaurant)
    db.commit()

    return MessageResponse(message="Restaurant deleted successfully")


# ---------------- GET RESTAURANT ----------------

def get_restaurant(db:Session,restaurant_id:int)->RestaurantResponse:

    restaurant=db.query(Restaurant).filter(Restaurant.restaurant_id==restaurant_id).first()

    if restaurant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Restaurant not found"
        )

    return RestaurantResponse.model_validate(restaurant)


# ---------------- LIST RESTAURANTS ----------------

def get_all_restaurants(db:Session)->RestaurantListResponse:

    restaurants=db.query(Restaurant).all()

    return RestaurantListResponse(
        restaurants=[RestaurantResponse.model_validate(r) for r in restaurants]
    )
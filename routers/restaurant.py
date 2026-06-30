from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.restaurant import CreateRestaurantRequest,UpdateRestaurantRequest,RestaurantResponse,RestaurantListResponse,MessageResponse
from services.restaurant import create_restaurant,update_restaurant,delete_restaurant,get_restaurant,get_all_restaurants
from services.audit import create_audit_log
from dependencies.roles import role_required

router=APIRouter(prefix="/restaurant",tags=["Restaurant"])


# ---------------- CREATE RESTAURANT ----------------

@router.post("/",response_model=RestaurantResponse)
def create_restaurant_api(
    request:CreateRestaurantRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    r = create_restaurant(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Restaurant",
        activity="CreateRestaurant",
        description=f"Created restaurant {r.restaurant_id if hasattr(r,'restaurant_id') else 'unknown'}",
        ip_address=None,
    )
    return r


# ---------------- UPDATE RESTAURANT ----------------

@router.put("/{restaurant_id}",response_model=RestaurantResponse)
def update_restaurant_api(
    restaurant_id:int,
    request:UpdateRestaurantRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    r = update_restaurant(db,restaurant_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Restaurant",
        activity="UpdateRestaurant",
        description=f"Updated restaurant {restaurant_id}",
        ip_address=None,
    )
    return r


# ---------------- DELETE RESTAURANT ----------------

@router.delete("/{restaurant_id}",response_model=MessageResponse)
def delete_restaurant_api(
    restaurant_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin"))
):
    resp = delete_restaurant(db,restaurant_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Restaurant",
        activity="DeleteRestaurant",
        description=f"Deleted restaurant {restaurant_id}",
        ip_address=None,
    )
    return resp


# ---------------- GET SINGLE RESTAURANT ----------------

@router.get("/{restaurant_id}",response_model=RestaurantResponse)
def get_restaurant_api(
    restaurant_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer","Chef"))
):
    r = get_restaurant(db,restaurant_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Restaurant",
        activity="ViewRestaurant",
        description=f"Viewed restaurant {restaurant_id}",
        ip_address=None,
    )
    return r


# ---------------- GET ALL RESTAURANTS ----------------

@router.get("/",response_model=RestaurantListResponse)
def get_all_restaurants_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer","Chef"))
):
    rs = get_all_restaurants(db)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Restaurant",
        activity="ListRestaurants",
        description="Viewed all restaurants",
        ip_address=None,
    )
    return rs
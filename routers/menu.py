from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.menu import CreateCategoryRequest,UpdateCategoryRequest,CreateMenuItemRequest,UpdateMenuItemRequest,CategoryResponse,MenuItemResponse,MenuListResponse,MessageResponse
from services.menu import create_category,update_category,delete_category,get_categories,create_menu_item,update_menu_item,delete_menu_item,get_menu_items
from services.audit import create_audit_log
from dependencies.roles import role_required

router=APIRouter(prefix="/menu",tags=["Menu"])


# ---------------- CATEGORY APIs ----------------

@router.post("/category",response_model=CategoryResponse)
def create_category_api(
    request:CreateCategoryRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    category = create_category(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Menu",
        activity="CreateCategory",
        description=f"Created category {category.category_name} for restaurant {request.restaurant_id}",
        ip_address=None,
    )
    return category


@router.put("/category/{category_id}",response_model=CategoryResponse)
def update_category_api(
    category_id:int,
    request:UpdateCategoryRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    category = update_category(db,category_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Menu",
        activity="UpdateCategory",
        description=f"Updated category {category.category_name} (id={category_id})",
        ip_address=None,
    )
    return category


@router.delete("/category/{category_id}",response_model=MessageResponse)
def delete_category_api(
    category_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    response = delete_category(db,category_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Menu",
        activity="DeleteCategory",
        description=f"Deleted category id={category_id}",
        ip_address=None,
    )
    return response


@router.get("/category/{restaurant_id}",response_model=list[CategoryResponse])
def get_categories_api(
    restaurant_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer"))
):
    return get_categories(db,restaurant_id)


# ---------------- MENU ITEM APIs ----------------

@router.post("/item",response_model=MenuItemResponse)
def create_menu_item_api(
    request:CreateMenuItemRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    item = create_menu_item(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Menu",
        activity="CreateMenuItem",
        description=f"Created menu item {item.item_name} in restaurant {request.restaurant_id}",
        ip_address=None,
    )
    return item


@router.put("/item/{menu_item_id}",response_model=MenuItemResponse)
def update_menu_item_api(
    menu_item_id:int,
    request:UpdateMenuItemRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    item = update_menu_item(db,menu_item_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Menu",
        activity="UpdateMenuItem",
        description=f"Updated menu item {item.item_name} (id={menu_item_id})",
        ip_address=None,
    )
    return item


@router.delete("/item/{menu_item_id}",response_model=MessageResponse)
def delete_menu_item_api(
    menu_item_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    response = delete_menu_item(db,menu_item_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Menu",
        activity="DeleteMenuItem",
        description=f"Deleted menu item id={menu_item_id}",
        ip_address=None,
    )
    return response


@router.get("/items/{restaurant_id}",response_model=MenuListResponse)
def get_menu_items_api(
    restaurant_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager","Waiter","Customer"))
):
    return get_menu_items(db,restaurant_id)
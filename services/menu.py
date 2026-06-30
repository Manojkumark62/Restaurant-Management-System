from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.menu_item import MenuItem
from models.category import Category
from schemas.menu import CreateCategoryRequest,UpdateCategoryRequest,CreateMenuItemRequest,UpdateMenuItemRequest,CategoryResponse,MenuItemResponse,MenuListResponse,MessageResponse


# ---------------- CATEGORY ----------------

def create_category(db:Session,request:CreateCategoryRequest)->CategoryResponse:

    category=db.query(Category).filter(
        Category.restaurant_id==request.restaurant_id,
        Category.category_name==request.category_name
    ).first()

    if category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category already exists"
        )

    category=Category(
        restaurant_id=request.restaurant_id,
        category_name=request.category_name,
        description=request.description
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return CategoryResponse.model_validate(category)


def update_category(db:Session,category_id:int,request:UpdateCategoryRequest)->CategoryResponse:

    category=db.query(Category).filter(Category.category_id==category_id).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    category.category_name=request.category_name
    category.description=request.description

    db.commit()
    db.refresh(category)

    return CategoryResponse.model_validate(category)


def delete_category(db:Session,category_id:int)->MessageResponse:

    category=db.query(Category).filter(Category.category_id==category_id).first()

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    db.delete(category)
    db.commit()

    return MessageResponse(message="Category deleted successfully")


def get_categories(db:Session,restaurant_id:int)->list[CategoryResponse]:

    categories=db.query(Category).filter(Category.restaurant_id==restaurant_id).all()

    return [CategoryResponse.model_validate(c) for c in categories]


# ---------------- MENU ITEM ----------------

def create_menu_item(db:Session,request:CreateMenuItemRequest)->MenuItemResponse:

    item=MenuItem(
        category_id=request.category_id,
        restaurant_id=request.restaurant_id,
        item_name=request.item_name,
        description=request.description,
        price=request.price,
        image=request.image,
        is_available=request.is_available
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return MenuItemResponse.model_validate(item)


def update_menu_item(db:Session,menu_item_id:int,request:UpdateMenuItemRequest)->MenuItemResponse:

    item=db.query(MenuItem).filter(MenuItem.menu_item_id==menu_item_id).first()

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    item.category_id=request.category_id
    item.restaurant_id=request.restaurant_id
    item.item_name=request.item_name
    item.description=request.description
    item.price=request.price
    item.image=request.image
    item.is_available=request.is_available

    db.commit()
    db.refresh(item)

    return MenuItemResponse.model_validate(item)


def delete_menu_item(db:Session,menu_item_id:int)->MessageResponse:

    item=db.query(MenuItem).filter(MenuItem.menu_item_id==menu_item_id).first()

    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    db.delete(item)
    db.commit()

    return MessageResponse(message="Menu item deleted successfully")


def get_menu_items(db:Session,restaurant_id:int)->MenuListResponse:

    items=db.query(MenuItem).filter(MenuItem.restaurant_id==restaurant_id).all()

    return MenuListResponse(
        menu_items=[MenuItemResponse.model_validate(i) for i in items]
    )
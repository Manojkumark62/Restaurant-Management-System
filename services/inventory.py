from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from models.ingredient import Ingredient
from models.inventory import Inventory
from schemas.inventory import CreateIngredientRequest,UpdateIngredientRequest,IngredientResponse,MessageResponse, InventoryResponse,LowStockResponse


def create_ingredient(db:Session,request:CreateIngredientRequest)->IngredientResponse:

    ingredient=db.query(Ingredient).filter(
        Ingredient.restaurant_id==request.restaurant_id,
        Ingredient.ingredient_name==request.ingredient_name
    ).first()

    if ingredient:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ingredient already exists"
        )

    ingredient=Ingredient(
        restaurant_id=request.restaurant_id,
        ingredient_name=request.ingredient_name,
        unit=request.unit,
        unit_price=request.unit_price,
        supplier_name=request.supplier_name
    )

    db.add(ingredient)
    db.commit()
    db.refresh(ingredient)

    inventory=Inventory(
        ingredient_id=ingredient.ingredient_id,
        stock_quantity=0,
        minimum_stock=10
    )

    db.add(inventory)
    db.commit()

    return IngredientResponse.model_validate(ingredient)


def update_ingredient(db:Session,ingredient_id:int,request:UpdateIngredientRequest)->IngredientResponse:

    ingredient=db.query(Ingredient).filter(Ingredient.ingredient_id==ingredient_id).first()

    if ingredient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ingredient not found"
        )

    ingredient.ingredient_name=request.ingredient_name
    ingredient.unit=request.unit
    ingredient.unit_price=request.unit_price
    ingredient.supplier_name=request.supplier_name

    db.commit()
    db.refresh(ingredient)

    return IngredientResponse.model_validate(ingredient)


def delete_ingredient(db:Session,ingredient_id:int)->MessageResponse:

    ingredient=db.query(Ingredient).filter(Ingredient.ingredient_id==ingredient_id).first()

    if ingredient is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ingredient not found"
        )

    inventory=db.query(Inventory).filter(Inventory.ingredient_id==ingredient_id).first()

    if inventory:
        db.delete(inventory)

    db.delete(ingredient)
    db.commit()

    return MessageResponse(message="Ingredient deleted successfully")


def stock_in(db:Session,ingredient_id:int,quantity:float)->InventoryResponse:

    inventory=db.query(Inventory).filter(Inventory.ingredient_id==ingredient_id).first()

    if inventory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found"
        )

    inventory.stock_quantity+=quantity

    db.commit()
    db.refresh(inventory)

    return InventoryResponse.model_validate(inventory)


def stock_out(db:Session,ingredient_id:int,quantity:float)->InventoryResponse:

    inventory=db.query(Inventory).filter(Inventory.ingredient_id==ingredient_id).first()

    if inventory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inventory not found"
        )

    if inventory.stock_quantity<quantity:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Insufficient stock"
        )

    inventory.stock_quantity-=quantity

    db.commit()
    db.refresh(inventory)

    return InventoryResponse.model_validate(inventory)


def low_stock_alert(db:Session)->LowStockResponse:

    inventory=db.query(Inventory).filter(
        Inventory.stock_quantity<=Inventory.minimum_stock
    ).all()

    return LowStockResponse(inventory=[
        InventoryResponse.model_validate(item) for item in inventory
    ])
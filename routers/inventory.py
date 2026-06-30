from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.inventory import CreateIngredientRequest,UpdateIngredientRequest,StockRequest,IngredientResponse,InventoryResponse,LowStockResponse,MessageResponse
from services.inventory import create_ingredient,update_ingredient,delete_ingredient,stock_in,stock_out,low_stock_alert
from services.audit import create_audit_log
from dependencies.roles import role_required

router=APIRouter(prefix="/inventory",tags=["Inventory"])


@router.post("/ingredient",response_model=IngredientResponse)
def create_ingredient_api(
    request:CreateIngredientRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    ingredient = create_ingredient(db,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Inventory",
        activity="CreateIngredient",
        description=f"Created ingredient {ingredient.name if hasattr(ingredient,'name') else ingredient.ingredient_id}",
        ip_address=None,
    )
    return ingredient


@router.put("/ingredient/{ingredient_id}",response_model=IngredientResponse)
def update_ingredient_api(
    ingredient_id:int,
    request:UpdateIngredientRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    ing = update_ingredient(db,ingredient_id,request)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Inventory",
        activity="UpdateIngredient",
        description=f"Updated ingredient {ingredient_id}",
        ip_address=None,
    )
    return ing


@router.delete("/ingredient/{ingredient_id}",response_model=MessageResponse)
def delete_ingredient_api(
    ingredient_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    resp = delete_ingredient(db,ingredient_id)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Inventory",
        activity="DeleteIngredient",
        description=f"Deleted ingredient {ingredient_id}",
        ip_address=None,
    )
    return resp


@router.put("/stock-in/{ingredient_id}",response_model=InventoryResponse)
def stock_in_api(
    ingredient_id:int,
    request:StockRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    inv = stock_in(db,ingredient_id,request.quantity)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Inventory",
        activity="StockIn",
        description=f"Stocked in {request.quantity} for ingredient {ingredient_id}",
        ip_address=None,
    )
    return inv


@router.put("/stock-out/{ingredient_id}",response_model=InventoryResponse)
def stock_out_api(
    ingredient_id:int,
    request:StockRequest,
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    inv = stock_out(db,ingredient_id,request.quantity)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Inventory",
        activity="StockOut",
        description=f"Stocked out {request.quantity} for ingredient {ingredient_id}",
        ip_address=None,
    )
    return inv


@router.get("/low-stock",response_model=LowStockResponse)
def low_stock_alert_api(
    db:Session=Depends(get_db),
    current_user=Depends(role_required("Admin","Manager"))
):
    low = low_stock_alert(db)
    create_audit_log(
        db,
        user_id=current_user.user_id,
        module="Inventory",
        activity="LowStockView",
        description="Viewed low stock alerts",
        ip_address=None,
    )
    return low
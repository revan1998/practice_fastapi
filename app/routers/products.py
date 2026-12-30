from fastapi import APIRouter,Depends
from app.dependencies import get_current_user
router=APIRouter()
@router.get("/products")
def get_products():
    return {
        "msg":"All products"
    }


@router.get("/products/{product_id}")
def get_product_id(product_id:int):
    return {
        "product_id":product_id
    }

@router.post("/products")
def create_product(user=Depends(get_current_user)):
    return {
        "msg":"product created",
        "user":user
    }
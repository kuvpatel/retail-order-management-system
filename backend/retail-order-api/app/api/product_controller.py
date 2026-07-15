from fastapi import (
    APIRouter,
    Depends,
    Query
)

from app.dependencies.dependencies import get_product_service
from app.schemas.product_response import ProductResponse
from app.services.product_service import ProductService
    
router = APIRouter(prefix="/products",tags=["Products"])
    
# get all products    
@router.get(
    "",
    response_model=list[ProductResponse],
    summary="Get all products"
)
def get_products(
    service: ProductService = Depends(get_product_service)):
    return service.get_all_products()

# get products by category
@router.get(
    "/category_id",
    response_model=list[ProductResponse],
    summary="Get products by category"
)
def get_products_by_category(
    category_id: int = Query(
        ...,
        gt=0
    ),
    service: ProductService = Depends(get_product_service)):
    return (
        service.get_products_by_category(
            category_id
        )
    )
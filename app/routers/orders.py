from fastapi import APIRouter, Depends, Query, Path, HTTPException, Request
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.schemas.order_schema import OrderListResponse
from app.services.order_service import get_orders
from app.limiter import limiter

router = APIRouter(
    prefix="/api/orders",
    tags=["Orders"]
)

@router.get(
    "",
    response_model=OrderListResponse,
    description="Retrieve all orders or optionally filter by a specific order ID via query parameter."
)
@limiter.limit("60/minute")
def read_orders(
    request: Request,
    order_id: Optional[int] = Query(None, description="Optional Order ID to filter the results, must be a positive integer", ge=1),
    db: Session = Depends(get_db)
):
    """
    Get a list of all orders.
    
    If `order_id` is provided in the query parameters, it will return a list containing only that specific order.
    Calculates the order total, total paid (excluding refunded payments), and the balance due on the fly.
    """
    orders = get_orders(db, order_id=order_id)
    return {
        "status": "success",
        "count": len(orders),
        "data": orders
    }

@router.get(
    "/{order_id}",
    response_model=OrderListResponse,
    description="Retrieve a single order by its ID."
)
@limiter.limit("60/minute")
def read_order_by_path(
    request: Request,
    order_id: int = Path(..., description="The ID of the order to retrieve, must be a positive integer", gt=0),
    db: Session = Depends(get_db)
):
    """
    Get a single order by passing the order ID in the URL path.
    
    Returns the same structure as the list endpoint, but guarantees at most one result in the `data` array.
    Raises a 404 error if the order is not found.
    """
    orders = get_orders(db, order_id=order_id)
    if not orders:
        raise HTTPException(status_code=404, detail="Order not found")
        
    return {
        "status": "success",
        "count": len(orders),
        "data": orders
    }

from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import date

class ItemResponse(BaseModel):
    order_item_id: int
    item_id: int
    item_name: str
    category: str
    menu: str
    size: Optional[str]
    unit_price: float
    qty: int
    line_total: float
    
    model_config = ConfigDict(from_attributes=True)

class PaymentResponse(BaseModel):
    payment_ref: str
    payment_date: date
    amount_due: float
    tips: float
    discount: float
    total_paid: float
    payment_type: str
    payment_status: str
    
    model_config = ConfigDict(from_attributes=True)

class OrderDetailResponse(BaseModel):
    order_id: int
    order_date: date
    order_status: str
    items: List[ItemResponse]
    order_total: float
    payments: List[PaymentResponse]
    total_paid: float
    balance_due: float
    
    model_config = ConfigDict(from_attributes=True)

class OrderListResponse(BaseModel):
    status: str
    count: int
    data: List[OrderDetailResponse]

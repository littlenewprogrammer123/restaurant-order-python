from sqlalchemy.orm import Session, joinedload
from app.models.orm_models import Order, OrderItem, Payment, MenuItem, Category, Menu
from app.schemas.order_schema import OrderDetailResponse, ItemResponse, PaymentResponse
from typing import List, Optional

def get_orders(db: Session, order_id: Optional[int] = None) -> List[OrderDetailResponse]:
    query = db.query(Order).options(
        joinedload(Order.items).joinedload(OrderItem.menu_item).joinedload(MenuItem.category),
        joinedload(Order.items).joinedload(OrderItem.menu_item).joinedload(MenuItem.menu),
        joinedload(Order.payments)
    )
    
    if order_id is not None:
        query = query.filter(Order.id == order_id)
        
    orders_db = query.all()
    
    result = []
    for order in orders_db:
        # Calculate totals
        order_total = sum(float(item.total) for item in order.items)
        
        # Calculate total_paid (exclude 'Refunded' payments)
        total_paid = sum(float(payment.total_paid) for payment in order.payments if payment.payment_status != 'Refunded')
        
        # Calculate balance_due
        # According to requirements: balance_due = amount_due - total_paid
        # The amount_due is defined on the payments table. 
        # If there are multiple payments, we can take the amount_due from the first payment (as it usually represents the full order amount),
        # or we can use the order_total if amount_due is missing.
        amount_due = float(order.payments[0].amount_due) if order.payments else order_total
        balance_due = amount_due - total_paid
        
        # Map items
        items_res = []
        for item in order.items:
            items_res.append(ItemResponse(
                order_item_id=item.id,
                item_id=item.item_id,
                item_name=item.menu_item.name,
                category=item.menu_item.category.name if item.menu_item.category else "Unknown",
                menu=item.menu_item.menu.name if item.menu_item.menu else "Unknown",
                size=item.size,
                unit_price=float(item.price),
                qty=item.qty,
                line_total=float(item.total)
            ))
            
        # Map payments
        payments_res = []
        for payment in order.payments:
            payments_res.append(PaymentResponse(
                payment_ref=payment.payment_ref,
                payment_date=payment.payment_date,
                amount_due=float(payment.amount_due),
                tips=float(payment.tips),
                discount=float(payment.discount),
                total_paid=float(payment.total_paid),
                payment_type=payment.payment_type,
                payment_status=payment.payment_status
            ))
            
        result.append(OrderDetailResponse(
            order_id=order.id,
            order_date=order.order_date,
            order_status=order.status,
            items=items_res,
            order_total=order_total,
            payments=payments_res,
            total_paid=total_paid,
            balance_due=balance_due
        ))
        
    return result

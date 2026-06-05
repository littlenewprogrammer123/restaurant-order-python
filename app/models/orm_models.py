from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.database import Base

class Menu(Base):
    __tablename__ = "menus"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    menu_id = Column(Integer, ForeignKey("menus.id"))
    
    menu = relationship("Menu")

class MenuItem(Base):
    __tablename__ = "menu_items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
    menu_id = Column(Integer, ForeignKey("menus.id"))
    
    category = relationship("Category")
    menu = relationship("Menu")

class ItemSize(Base):
    __tablename__ = "item_sizes"
    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("menu_items.id"), nullable=False)
    size = Column(String(50))
    price = Column(Numeric(10, 4), nullable=False)
    
    item = relationship("MenuItem")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    order_date = Column(Date, nullable=False)
    status = Column(String(50), nullable=False, default="Pending")
    
    items = relationship("OrderItem", back_populates="order")
    payments = relationship("Payment", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    item_id = Column(Integer, ForeignKey("menu_items.id"), nullable=False)
    size = Column(String(50))
    price = Column(Numeric(10, 4), nullable=False)
    qty = Column(Integer, nullable=False)
    total = Column(Numeric(10, 4), nullable=False)
    status = Column(String(50), nullable=False, default="Completed")
    
    order = relationship("Order", back_populates="items")
    menu_item = relationship("MenuItem")

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    payment_date = Column(Date, nullable=False)
    payment_ref = Column(String(50), nullable=False)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    amount_due = Column(Numeric(10, 4), nullable=False)
    tips = Column(Numeric(10, 4), nullable=False, default=0)
    discount = Column(Numeric(10, 4), nullable=False, default=0)
    total_paid = Column(Numeric(10, 4), nullable=False)
    payment_type = Column(Enum('Card', 'Cash'), nullable=False)
    payment_status = Column(Enum('Completed', 'Refunded', 'Pending'), nullable=False, default="Completed")
    
    order = relationship("Order", back_populates="payments")

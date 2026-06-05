# Restaurant Order Management System — Python (FastAPI)

## Assessment Task Answers

### Task 1: Data Analysis & Findings

**Order & Payment Findings:**
- 11 orders total (Order IDs 10–20), all dated Oct 2025
- Orders 11, 14, 16, 18, 19, 20 use split payments (Cash + Card combined)
- Order 15 is fully Refunded — payment status = Refunded, balance remains outstanding
- Order 19 is the highest value order (£72.13), paid via cash + card split
- Order 14 is the most complex order — 8 line items, 2 payments, total £42.82

**Data Quality Findings:**
- Row 40 is missing from order_items data (sequence jumps 39 → 41)
- Several prices have 4–5 decimal places (e.g. 2.75655, 5.63982) — indicates floating point rounding issue in the source system, prices should be stored as DECIMAL(10,2)
- Same item ordered twice in same order with different prices (Order 14: Item 1 at 2.75655 and 2.7556) — suggests dynamic pricing or a data entry error
- Order_items prices do not always match menu item_sizes prices — actual charged price differs from menu price, system likely allows price overrides at point of sale
- Tips and discounts only appear on some orders (Orders 12, 13, 18) — not consistently applied

**Menu Structure Findings:**
- 10 menu items across 2 menus (Food and Drinks) and 5 categories
- Items 1, 6, 8 have size variants (Small/Large) with different prices
- Items without size variants have a single fixed price
- Menu structure is normalised across 3 tables: menus → categories → menu_items → item_sizes

### Task 2: Python API — Setup & Run

**Requirements:**
- Python 3.10+
- MySQL 8+ (with restaurant_db already seeded)

**Installation:**
```bash
git clone https://github.com/littlenewprogrammer123/restaurant-order-python.git
cd restaurant-order-python
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your MySQL credentials
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**API Endpoints:**
- `GET http://localhost:8000/api/orders` — All orders
- `GET http://localhost:8000/api/orders?order_id=10` — Filter by order
- `GET http://localhost:8000/api/orders/10` — Single order by path param
- `GET http://localhost:8000/docs` — Interactive Swagger UI documentation

**Same sample response structure as PHP project above.**

**Cart UI Mockup Screenshot:**
![Cart UI Mockup](cart_screenshot.png)

**Security implemented:**
- SQLAlchemy ORM only (no raw SQL)
- Pydantic v2 input validation
- Rate limiting via SlowAPI (60 req/min per IP)
- CORS middleware configured
- Global exception handler (no stack traces exposed)
- Credentials via .env only

**Performance:**
- SQLAlchemy joinedload to avoid N+1 queries
- Connection pooling (pool_size=10, max_overflow=20)

**Documentation:**
- Swagger UI auto-generated at /docs
- ReDoc at /redoc

**AI Assistance Used:**
AI coding assistance was used for boilerplate (project structure, ORM model scaffolding, Pydantic schema generation). Business logic (split payment calculation, refund handling, balance_due computation) was written and verified manually.

---
**GitHub:** https://github.com/littlenewprogrammer123/restaurant-order-python

# Restaurant API (Python)

A modern, high-performance port of the Restaurant API using Python, FastAPI, and SQLAlchemy.

## Tech Stack
- **Python 3.10+**
- **FastAPI**: High performance web framework.
- **SQLAlchemy**: ORM for database queries, using connection pooling.
- **Pydantic V2**: For strict data validation and serialization.
- **SlowAPI**: Rate limiting.

## Setup Instructions

1. Change directory to the project folder:
   ```bash
   cd d:\FIN Infocom\restaurant-api-python
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Ensure your `.env` file matches your MySQL setup. By default it uses `root` with no password connecting to `restaurant_db`.

5. Run the server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Documentation & Swagger UI
FastAPI auto-generates interactive API documentation. Once the server is running, visit:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## API Endpoints

### 1. Get All Orders
Retrieve all orders from the database.
```bash
curl -X GET "http://localhost:8000/api/orders"
```

### 2. Get Order by ID
Retrieve a specific order by ID (e.g., ID 10).
```bash
curl -X GET "http://localhost:8000/api/orders/10"
```

### 3. Filter All Orders by ID
Retrieve a specific order by passing the ID as a query parameter.
```bash
curl -X GET "http://localhost:8000/api/orders?order_id=10"
```

## Features
- **N+1 Query Prevention**: Relationships are eagerly loaded via SQLAlchemy `joinedload`.
- **Dynamic Calculation**: `order_total`, `total_paid`, and `balance_due` are calculated on the fly.
- **Rate Limiting**: Configured to max 60 requests per minute per IP.
- **Global Error Handling**: Prevents stack traces from leaking to the client, returning formatted JSON errors instead.

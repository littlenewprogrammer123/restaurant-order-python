from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.routers import orders
from app.limiter import limiter

app = FastAPI(
    title="Restaurant API (Python)",
    description="A Python FastAPI port of the Restaurant API using SQLAlchemy.",
    version="1.0.0"
)

# Rate limiter setup
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"status": "error", "detail": "An internal server error occurred."}
    )

# Include routers
app.include_router(orders.router)

# Rate limiting applied globally or per router route? The instruction says:
# "Rate limiting: slowapi, max 60 requests/minute per IP"
# Let's apply it to all routes in the orders router by modifying the main app, or just add a dependency.
# SlowAPI works by adding a decorator. Since we can't easily globally apply the `@limiter.limit` decorator to all included routers in FastAPI directly without explicit injection, we will add it to a middleware, or explicitly decorate the routes.
# Actually, the simplest way is to apply it in the router file or add it directly here if we had the routes.
# Wait, let's update `orders.py` to use the limiter, or we can just apply a global middleware.

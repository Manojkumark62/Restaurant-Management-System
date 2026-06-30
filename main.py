from fastapi import FastAPI
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi import _rate_limit_exceeded_handler
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from database import *
from roll_seeder import seed_roles

from rate_limit import limiter

from routers.auth import router as auth_router
from routers.role import router as role_router
from routers.restaurant import router as restaurant_router
from routers.customer import router as customer_router
from routers.table import router as table_router
from routers.menu import router as menu_router
from routers.order import router as order_router
from routers.kitchen import router as kitchen_router
from routers.billing import router as billing_router
from routers.inventory import router as inventory_router
from routers.report import router as report_router
from routers.notification import router as notification_router
from routers.audit import router as audit_router

Base.metadata.create_all(bind=engine)

app = FastAPI()


# ---------------- RATE LIMIT ----------------

app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


# ---------------- CORS ----------------

origins = [
    "http://localhost:3000",
    "https://stackly.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ---------------- ROUTERS ----------------

app.include_router(auth_router)
app.include_router(role_router)
app.include_router(restaurant_router)
app.include_router(customer_router)
app.include_router(table_router)
app.include_router(menu_router)
app.include_router(order_router)
app.include_router(kitchen_router)
app.include_router(billing_router)
app.include_router(inventory_router)
app.include_router(report_router)
app.include_router(notification_router)
app.include_router(audit_router)


# ---------------- CUSTOM RATE LIMIT RESPONSE ----------------

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request, exc):
    return JSONResponse(
        status_code=429,
        content={"message": "Too many requests, please try again later."}
    )


@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    seed_roles(db)
    db.close()
    # Ensure `kitchen_order_code` column exists for kitchen_orders table
    try:
        from sqlalchemy import inspect, text
        inspector = inspect(engine)
        if 'kitchen_orders' in inspector.get_table_names():
            cols = [c['name'] for c in inspector.get_columns('kitchen_orders')]
            if 'kitchen_order_code' not in cols:
                with engine.begin() as conn:
                    conn.execute(text("ALTER TABLE kitchen_orders ADD COLUMN kitchen_order_code VARCHAR(50)"))
                    conn.execute(text("UPDATE kitchen_orders SET kitchen_order_code = CONCAT('KO-', kitchen_order_id) WHERE kitchen_order_code IS NULL"))
                    conn.execute(text("ALTER TABLE kitchen_orders MODIFY kitchen_order_code VARCHAR(50) NOT NULL"))
                    conn.execute(text("ALTER TABLE kitchen_orders ADD UNIQUE INDEX ux_kitchen_order_code (kitchen_order_code)"))
    except Exception:
        # don't crash startup for migration issues; log minimal info
        pass
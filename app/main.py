from fastapi import FastAPI
from app.auth.router import router as auth_router
from app.tax.router import router as tax_router
from app.db.session import engine
from app.db.base import Base

# Import all models to register them with Base
from app.users.models import User
from app.subscriptions.models import SubscriptionPlan, UserSubscription, UsageRecord


app = FastAPI(title="Finance & Tax SaaS")

# Create tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def health_check():
    return {" status": "Backend running successfully 🚀"}

# ✅ prefixes & tags already defined inside routers
app.include_router(auth_router)
app.include_router(tax_router)

# Import subscriptions router
from app.subscriptions.router import router as subscriptions_router
app.include_router(subscriptions_router)


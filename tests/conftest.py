import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient
from app.main import app
from app.db.base import Base
from app.core.deps import get_db, get_current_user
from app.users.models import User

# Use in-memory SQLite for testing speed and isolation
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="module")
def db_session():
    """Create a fresh database for tests."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    
    # Seed Plans
    from app.subscriptions.models import SubscriptionPlan
    from decimal import Decimal
    
    if not db.query(SubscriptionPlan).first():
        plans = [
            SubscriptionPlan(name="free", display_name="Free Plan", price_monthly=Decimal("0.00"), max_calculations_per_month=100),
            SubscriptionPlan(name="pro", display_name="Pro Plan", price_monthly=Decimal("29.00"), max_calculations_per_month=1000),
            SubscriptionPlan(name="enterprise", display_name="Enterprise Plan", price_monthly=Decimal("99.00"), max_calculations_per_month=-1)
        ]
        for plan in plans:
            db.add(plan)
        db.commit()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

@pytest.fixture
def normal_user_token(client, db_session):
    """Create a test user, assign free plan, and return token."""
    # Create user
    user_data = {"email": "test@example.com", "password": "password123"}
    client.post("/auth/register", json=user_data)
    
    # Assign Subscription manually (since auth router doesn't do it yet)
    from app.users.models import User
    from app.subscriptions.models import UserSubscription, SubscriptionPlan
    
    user = db_session.query(User).filter(User.email == "test@example.com").first()
    free_plan = db_session.query(SubscriptionPlan).filter(SubscriptionPlan.name == "free").first()
    
    import datetime
    sub = UserSubscription(
        user_id=user.id,
        plan_id=free_plan.id,
        status="active"
    )
    db_session.add(sub)
    db_session.commit()
    
    # Login
    response = client.post("/auth/login", data={"username": "test@example.com", "password": "password123"})
    token = response.json()["access_token"]
    return token

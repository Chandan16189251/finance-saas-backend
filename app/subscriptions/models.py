from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from decimal import Decimal
from app.db.base import Base



class SubscriptionPlan(Base):
    """
    Defines available subscription tiers.
    
    Examples:
    - Free: $0/month, 100 calculations
    - Pro: $29/month, 1000 calculations
    - Enterprise: $99/month, unlimited calculations
    """
    __tablename__ = "subscription_plans"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)  # "free", "pro", "enterprise"
    display_name = Column(String, nullable=False)  # "Free Plan", "Pro Plan"
    price_monthly = Column(Numeric(10, 2), nullable=False, default=Decimal("0.00"))
    max_calculations_per_month = Column(Integer, nullable=False)  # -1 for unlimited
    
    # Relationship
    subscriptions = relationship("UserSubscription", back_populates="plan")


class UserSubscription(Base):
    """
    Links users to their subscription plans.
    Tracks subscription status and dates.
    """
    __tablename__ = "user_subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    plan_id = Column(Integer, ForeignKey("subscription_plans.id"), nullable=False)
    status = Column(String, nullable=False, default="active")  # "active", "cancelled", "expired"
    start_date = Column(DateTime, nullable=False, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=True)  # None for active subscriptions
    
    # Relationships
    plan = relationship("SubscriptionPlan", back_populates="subscriptions")


class UsageRecord(Base):
    """
    Tracks API usage for billing and limit enforcement.
    Each record represents one API call.
    """
    __tablename__ = "usage_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    endpoint = Column(String, nullable=False)  # e.g., "/tax/calculate-income"
    timestamp = Column(DateTime, nullable=False, default=datetime.utcnow)
    request_metadata = Column(String, nullable=True)  # JSON string for additional data

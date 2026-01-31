from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from typing import Optional


class SubscriptionPlanResponse(BaseModel):
    """Response schema for subscription plans."""
    id: int
    name: str
    display_name: str
    price_monthly: Decimal
    max_calculations_per_month: int
    
    class Config:
        from_attributes = True


class UserSubscriptionResponse(BaseModel):
    """Response schema for user subscriptions."""
    id: int
    user_id: int
    plan_id: int
    status: str
    start_date: datetime
    end_date: Optional[datetime] = None
    plan: SubscriptionPlanResponse
    
    class Config:
        from_attributes = True


class UsageStatsResponse(BaseModel):
    """Response schema for usage statistics."""
    current_month_usage: int
    plan_limit: int
    remaining: int
    percentage_used: float
    plan_name: str


class UpgradePlanRequest(BaseModel):
    """Request schema for upgrading a user's plan."""
    user_id: int
    plan_name: str  # "free", "pro", "enterprise"

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.deps import get_db, get_current_user, get_current_admin_user
from app.users.models import User
from app.subscriptions.models import SubscriptionPlan, UserSubscription
from app.subscriptions.schemas import (
    SubscriptionPlanResponse,
    UserSubscriptionResponse,
    UsageStatsResponse,
    UpgradePlanRequest
)
from app.subscriptions.services.usage_tracker import (
    get_usage_count,
    check_usage_limit,
    get_user_subscription
)

router = APIRouter(
    prefix="/subscriptions",
    tags=["Subscriptions"]
)


@router.get("/plans", response_model=List[SubscriptionPlanResponse])
def list_plans(db: Session = Depends(get_db)):
    """
    List all available subscription plans.
    
    Public endpoint - no authentication required.
    Shows pricing and limits for Free, Pro, and Enterprise tiers.
    """
    plans = db.query(SubscriptionPlan).all()
    return plans


@router.get("/my-subscription", response_model=UserSubscriptionResponse)
def get_my_subscription(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get current user's active subscription.
    
    Returns subscription details including plan information.
    If user has no subscription, returns 404.
    """
    subscription = get_user_subscription(db, current_user.id)
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active subscription found. Please contact support."
        )
    
    return subscription


@router.get("/usage", response_model=UsageStatsResponse)
def get_usage_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get usage statistics for the current billing period.
    
    Shows:
    - Current month usage
    - Plan limit
    - Remaining calculations
    - Percentage used
    """
    can_proceed, current_usage, limit = check_usage_limit(db, current_user.id)
    
    subscription = get_user_subscription(db, current_user.id)
    plan_name = subscription.plan.display_name if subscription else "No Plan"
    
    if limit == -1:  # Unlimited
        remaining = -1
        percentage = 0.0
    else:
        remaining = max(0, limit - current_usage)
        percentage = (current_usage / limit * 100) if limit > 0 else 0.0
    
    return UsageStatsResponse(
        current_month_usage=current_usage,
        plan_limit=limit,
        remaining=remaining,
        percentage_used=round(percentage, 2),
        plan_name=plan_name
    )


@router.post("/upgrade")
def upgrade_plan(
    request: UpgradePlanRequest,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """
    Upgrade a user's subscription plan.
    
    Admin-only endpoint.
    In production, this would integrate with payment processing.
    """
    # Find the plan
    plan = db.query(SubscriptionPlan).filter(
        SubscriptionPlan.name == request.plan_name
    ).first()
    
    if not plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Plan '{request.plan_name}' not found"
        )
    
    # Find user's current subscription
    subscription = db.query(UserSubscription).filter(
        UserSubscription.user_id == request.user_id,
        UserSubscription.status == "active"
    ).first()
    
    if subscription:
        # Update existing subscription
        subscription.plan_id = plan.id
    else:
        # Create new subscription
        subscription = UserSubscription(
            user_id=request.user_id,
            plan_id=plan.id,
            status="active"
        )
        db.add(subscription)
    
    db.commit()
    db.refresh(subscription)
    
    return {
        "message": f"User upgraded to {plan.display_name}",
        "plan": plan.display_name,
        "limit": plan.max_calculations_per_month
    }

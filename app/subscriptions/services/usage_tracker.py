from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.subscriptions.models import UsageRecord, UserSubscription, SubscriptionPlan


def track_usage(db: Session, user_id: int, endpoint: str) -> UsageRecord:
    """
    Record an API call for usage tracking and billing.
    
    Args:
        db: Database session
        user_id: ID of the user making the request
        endpoint: API endpoint called (e.g., "/tax/calculate-income")
    
    Returns:
        UsageRecord: The created usage record
    """
    record = UsageRecord(
        user_id=user_id,
        endpoint=endpoint,
        timestamp=datetime.utcnow()
        # request_metadata can be added here if needed
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_usage_count(db: Session, user_id: int, start_date: datetime = None) -> int:
    """
    Get the number of API calls made by a user in the current billing period.
    
    Args:
        db: Database session
        user_id: ID of the user
        start_date: Start of billing period (defaults to start of current month)
    
    Returns:
        int: Number of API calls
    """
    if start_date is None:
        # Default to start of current month
        now = datetime.utcnow()
        start_date = datetime(now.year, now.month, 1)
    
    count = db.query(UsageRecord).filter(
        UsageRecord.user_id == user_id,
        UsageRecord.timestamp >= start_date
    ).count()
    
    return count


def check_usage_limit(db: Session, user_id: int) -> tuple[bool, int, int]:
    """
    Check if user has exceeded their usage limit.
    
    Args:
        db: Database session
        user_id: ID of the user
    
    Returns:
        tuple: (can_proceed, current_usage, limit)
            - can_proceed: True if user can make more requests
            - current_usage: Number of requests made this month
            - limit: User's plan limit
    """
    # Get user's active subscription
    subscription = db.query(UserSubscription).filter(
        UserSubscription.user_id == user_id,
        UserSubscription.status == "active"
    ).first()
    
    if not subscription:
        # No subscription = Free plan (will be auto-assigned)
        return False, 0, 0
    
    # Get plan details
    plan = db.query(SubscriptionPlan).filter(
        SubscriptionPlan.id == subscription.plan_id
    ).first()
    
    if not plan:
        return False, 0, 0
    
    # Check if unlimited
    if plan.max_calculations_per_month == -1:
        return True, 0, -1
    
    # Get current usage
    current_usage = get_usage_count(db, user_id)
    
    # Check limit
    can_proceed = current_usage < plan.max_calculations_per_month
    
    return can_proceed, current_usage, plan.max_calculations_per_month


def get_user_subscription(db: Session, user_id: int) -> UserSubscription:
    """
    Get user's active subscription.
    
    Args:
        db: Database session
        user_id: ID of the user
    
    Returns:
        UserSubscription: Active subscription or None
    """
    return db.query(UserSubscription).filter(
        UserSubscription.user_id == user_id,
        UserSubscription.status == "active"
    ).first()

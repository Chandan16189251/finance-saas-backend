from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.deps import get_current_user, get_db
from app.users.models import User
from app.tax.schemas import IncomeTaxRequest, TaxBreakdownResponse, GSTRequest, GSTResponse
from app.tax.services.income_tax import calculate_income_tax
from app.tax.services.gst import calculate_gst
from app.subscriptions.services.usage_tracker import check_usage_limit, track_usage

router = APIRouter(
    prefix="/tax",
    tags=["Tax"]
)


@router.post("/calculate-income", response_model=TaxBreakdownResponse)
def calculate_income_tax_endpoint(
    request: IncomeTaxRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Calculate Income Tax based on the provided income and regime.
    Enforces usage limits based on subscription plan.
    """
    # Check usage limit
    can_proceed, current, limit = check_usage_limit(db, current_user.id)
    if not can_proceed:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Usage limit exceeded. You have used {current}/{limit} requests."
        )

    # Track usage
    track_usage(db, current_user.id, "/tax/calculate-income")

    return calculate_income_tax(request.annual_income, request.regime)


@router.post("/calculate-gst", response_model=GSTResponse)
def calculate_gst_endpoint(
    request: GSTRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Calculate GST for a given amount and rate.
    Enforces usage limits based on subscription plan.
    """
    # Check usage limit
    can_proceed, current, limit = check_usage_limit(db, current_user.id)
    if not can_proceed:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Usage limit exceeded. You have used {current}/{limit} requests."
        )

    # Track usage
    track_usage(db, current_user.id, "/tax/calculate-gst")

    return calculate_gst(request.amount, request.gst_rate)


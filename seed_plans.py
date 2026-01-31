"""
Simple script to seed subscription plans.
Run this ONCE after tables are created.
"""
from decimal import Decimal
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.session import SessionLocal
from app.subscriptions.models import SubscriptionPlan

db = SessionLocal()

try:
    # Check if plans exist
    existing = db.query(SubscriptionPlan).first()
    if existing:
        print("✅ Plans already exist")
    else:
        plans = [
            SubscriptionPlan(
                name="free",
                display_name="Free Plan",
                price_monthly=Decimal("0.00"),
                max_calculations_per_month=100
            ),
            SubscriptionPlan(
                name="pro",
                display_name="Pro Plan",
                price_monthly=Decimal("29.00"),
                max_calculations_per_month=1000
            ),
            SubscriptionPlan(
                name="enterprise",
                display_name="Enterprise Plan",
                price_monthly=Decimal("99.00"),
                max_calculations_per_month=-1
            )
        ]
        
        for plan in plans:
            db.add(plan)
        
        db.commit()
        print("✅ Created 3 plans: Free, Pro, Enterprise")
finally:
    db.close()

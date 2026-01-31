"""
Seed script to populate subscription plans and assign default subscriptions.

Run this once to set up the initial plans:
- Free: $0/month, 100 calculations
- Pro: $29/month, 1000 calculations  
- Enterprise: $99/month, unlimited calculations
"""
from decimal import Decimal
# Import models first
from app.subscriptions.models import SubscriptionPlan, UserSubscription, UsageRecord
from app.users.models import User
from app.db.session import engine, SessionLocal
from app.db.base import Base


def seed_plans():
    """Create the three subscription plans."""
    db = SessionLocal()
    
    try:
        # Check if plans already exist
        existing = db.query(SubscriptionPlan).first()
        if existing:
            print("✅ Plans already exist, skipping seed")
            return
        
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
                max_calculations_per_month=-1  # Unlimited
            )
        ]
        
        for plan in plans:
            db.add(plan)
        
        db.commit()
        print("✅ Created 3 subscription plans: Free, Pro, Enterprise")
        
        # Assign Free plan to all existing users
        free_plan = db.query(SubscriptionPlan).filter(
            SubscriptionPlan.name == "free"
        ).first()
        
        users = db.query(User).all()
        for user in users:
            # Check if user already has a subscription
            existing_sub = db.query(UserSubscription).filter(
                UserSubscription.user_id == user.id
            ).first()
            
            if not existing_sub:
                subscription = UserSubscription(
                    user_id=user.id,
                    plan_id=free_plan.id,
                    status="active"
                )
                db.add(subscription)
        
        db.commit()
        print(f"✅ Assigned Free plan to {len(users)} existing users")
        
    except Exception as e:
        print(f"❌ Error seeding plans: {e}")
        db.rollback()
    finally:
        db.close()


def create_tables():
    """Create subscription tables."""
    print("Creating subscription tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created")



if __name__ == "__main__":
    print("🚀 Setting up subscription system...")
    create_tables()
    seed_plans()
    print("\n🎉 Subscription system ready!")

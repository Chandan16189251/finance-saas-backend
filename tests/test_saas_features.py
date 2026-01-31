"""
Manual Verification Guide for Phase 5 (SaaS Features)

1. Start Server: uvicorn app.main:app --reload
2. Swagger: http://127.0.0.1:8000/docs

Test Case 1: Check Plans
------------------------
Endpoint: GET /subscriptions/plans (Public)
Expected: 3 plans (Free, Pro, Enterprise)

Test Case 2: Check My Subscription (Regular User)
-------------------------------------------------
1. Login with user@example.com
2. Endpoint: GET /subscriptions/my-subscription
3. Expected: 200 OK, Plan: Free (auto-assigned by seed script)

Test Case 3: Check Usage Stats
------------------------------
1. Endpoint: GET /subscriptions/usage
2. Expected:
   {
     "current_month_usage": 0,
     "plan_limit": 100,
     "remaining": 100,
     "percentage_used": 0.0,
     "plan_name": "Free Plan"
   }

Test Case 4: Generate Usage
---------------------------
1. Call POST /tax/calculate-income (Valid request)
2. Call GET /subscriptions/usage
3. Expected: current_month_usage incremented by 1

Test Case 5: Upgrade Plan (Admin)
---------------------------------
1. Login with admin@example.com
2. Endpoint: POST /subscriptions/upgrade
   Body:
   {
     "user_id": 1,
     "plan_name": "pro"
   }
3. Expected: 200 OK, "User upgraded to Pro Plan"

Test Case 6 Check Upgraded Usage
--------------------------------
1. Login with user@example.com (User ID 1)
2. Endpoint: GET /subscriptions/usage
3. Expected: plan_limit incremented to 1000
"""
print(__doc__)

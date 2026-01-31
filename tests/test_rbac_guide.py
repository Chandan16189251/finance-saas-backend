"""
Manual RBAC Testing Guide

This guide walks you through testing Role-Based Access Control.

Steps:
1. Start the server: uvicorn app.main:app --reload
2. Open Swagger UI: http://127.0.0.1:8000/docs

Test Case 1: Register and test as Regular User
-----------------------------------------------
1. POST /auth/register
   Body:
   {
     "email": "user@example.com",
     "password": "password123",
     "role": "user"
   }
   
2. POST /auth/login
   Form data:
   - username: user@example.com
   - password: password123
   
   Copy the access_token from response

3. Click "Authorize" button (top right)
   Paste: Bearer <your_token>
   Click Authorize, then Close

4. GET /auth/me
   Expected: 200 OK with your user info (role: "user")

5. GET /auth/admin-only
   Expected: 403 Forbidden (Admin access required)

Test Case 2: Register and test as Admin
----------------------------------------
1. POST /auth/register
   Body:
   {
     "email": "admin@example.com",
     "password": "admin123",
     "role": "admin"
   }

2. POST /auth/login
   Form data:
   - username: admin@example.com
   - password: admin123
   
   Copy the access_token

3. Click "Authorize" and paste the new token

4. GET /auth/admin-only
   Expected: 200 OK with message "Welcome, Admin!"

Test Case 3: Test Tax Endpoints (Protected)
--------------------------------------------
1. Login as any user (user or admin)

2. POST /tax/calculate-income
   Body:
   {
     "annual_income": 900000,
     "age": 30,
     "regime": "new"
   }
   Expected: 200 OK with tax breakdown (41600.00 total tax)

3. POST /tax/calculate-gst
   Body:
   {
     "amount": 1000,
     "gst_rate": 18
   }
   Expected: 200 OK with GST calculation

✅ If all tests pass, RBAC is working correctly!
"""

print(__doc__)

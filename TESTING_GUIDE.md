# Complete Testing Guide - Finance & Tax SaaS Backend

## 🚀 Quick Start

Your server is already running at: **http://127.0.0.1:8000**

### Swagger UI (Interactive API Documentation)
**Open this link in your browser:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 📋 What We've Built (Phases 1-3)

### ✅ Phase 1: Authentication
- User Registration
- Login with JWT
- Protected Routes
- Token-based authentication

### ✅ Phase 2: Tax & Finance Logic
- Income Tax Calculator (India New Regime FY 24-25)
- GST Calculator
- Decimal precision for financial accuracy

### ✅ Phase 3: Role-Based Access Control (RBAC)
- User roles: `user`, `admin`, `auditor`
- Role-based route protection
- Admin-only endpoints

---

## 🧪 Complete Testing Workflow

### Step 1: Open Swagger UI
1. Open your browser
2. Navigate to: **http://127.0.0.1:8000/docs**
3. You should see the interactive API documentation

### Step 2: Test Health Check
1. Find the `GET /` endpoint (at the top)
2. Click "Try it out"
3. Click "Execute"
4. **Expected Result**: `{"status": "Backend running successfully 🚀"}`

---

## 🔐 Phase 1 Testing: Authentication

### Test 1.1: Register a Regular User
1. Find `POST /auth/register` in the **Auth** section
2. Click "Try it out"
3. Replace the request body with:
```json
{
  "email": "user@example.com",
  "password": "password123",
  "role": "user"
}
```
4. Click "Execute"
5. **Expected Result**: 200 OK with user details (id, email, role)

### Test 1.2: Register an Admin User
1. Use `POST /auth/register` again
2. Request body:
```json
{
  "email": "admin@example.com",
  "password": "admin123",
  "role": "admin"
}
```
3. Click "Execute"
4. **Expected Result**: 200 OK with admin user details

### Test 1.3: Login as Regular User
1. Find `POST /auth/login`
2. Click "Try it out"
3. Fill in the form:
   - **username**: `user@example.com`
   - **password**: `password123`
4. Click "Execute"
5. **Expected Result**: 200 OK with `access_token` and `token_type: "bearer"`
6. **COPY THE ACCESS TOKEN** (you'll need it next)

### Test 1.4: Authorize with Token
1. Click the **"Authorize"** button at the top right of Swagger UI (green lock icon)
2. In the popup, paste your token in the "Value" field
3. Click "Authorize"
4. Click "Close"
5. **You are now authenticated!** (The lock icons should now be closed)

### Test 1.5: Access Protected Route
1. Find `GET /auth/me`
2. Click "Try it out"
3. Click "Execute"
4. **Expected Result**: 200 OK with your user info
```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user"
}
```

---

## 🛡️ Phase 3 Testing: Role-Based Access Control

### Test 3.1: Try Admin Route as Regular User
1. Make sure you're logged in as `user@example.com` (from Test 1.3-1.4)
2. Find `GET /auth/admin-only`
3. Click "Try it out"
4. Click "Execute"
5. **Expected Result**: ❌ 403 Forbidden
```json
{
  "detail": "Admin access required"
}
```
**✅ This proves RBAC is working!**

### Test 3.2: Login as Admin
1. Click the "Authorize" button again
2. Click "Logout" to clear the previous token
3. Go to `POST /auth/login`
4. Login with admin credentials:
   - **username**: `admin@example.com`
   - **password**: `admin123`
5. Copy the new access token
6. Click "Authorize" and paste the admin token

### Test 3.3: Access Admin Route as Admin
1. Find `GET /auth/admin-only`
2. Click "Try it out"
3. Click "Execute"
4. **Expected Result**: ✅ 200 OK
```json
{
  "message": "Welcome, Admin!",
  "user": "admin@example.com",
  "role": "admin"
}
```
**✅ Admin access granted!**

---

## 💰 Phase 2 Testing: Tax Calculations

### Test 2.1: Calculate Income Tax (Low Income - Rebate Case)
1. Make sure you're logged in (any role works)
2. Find `POST /tax/calculate-income`
3. Click "Try it out"
4. Request body:
```json
{
  "annual_income": 500000,
  "age": 30,
  "regime": "new"
}
```
5. Click "Execute"
6. **Expected Result**: 200 OK
```json
{
  "taxable_income": 500000,
  "tax_on_income": 0.00,
  "cess": 0.00,
  "total_tax_payable": 0.00,
  "effective_rate_percent": 0.0
}
```
**Why 0?** Income under ₹7L gets rebate u/s 87A in New Regime

### Test 2.2: Calculate Income Tax (Mid Income)
1. Use `POST /tax/calculate-income`
2. Request body:
```json
{
  "annual_income": 900000,
  "age": 30,
  "regime": "new"
}
```
3. **Expected Result**:
```json
{
  "taxable_income": 900000,
  "tax_on_income": 40000.00,
  "cess": 1600.00,
  "total_tax_payable": 41600.00,
  "effective_rate_percent": 4.62
}
```

### Test 2.3: Calculate Income Tax (High Income)
1. Use `POST /tax/calculate-income`
2. Request body:
```json
{
  "annual_income": 1500000,
  "age": 30,
  "regime": "new"
}
```
3. **Expected Result**:
```json
{
  "total_tax_payable": 145600.00
}
```

### Test 2.4: Calculate GST
1. Find `POST /tax/calculate-gst`
2. Click "Try it out"
3. Request body:
```json
{
  "amount": 1000,
  "gst_rate": 18
}
```
4. **Expected Result**:
```json
{
  "net_amount": 1000,
  "gst_amount": 180.00,
  "total_amount": 1180.00
}
```

---

## 🎯 Summary of All Endpoints

| Endpoint | Method | Auth Required | Role Required | Purpose |
|----------|--------|---------------|---------------|---------|
| `/` | GET | No | - | Health check |
| `/auth/register` | POST | No | - | Register new user |
| `/auth/login` | POST | No | - | Login & get JWT token |
| `/auth/me` | GET | Yes | Any | Get current user info |
| `/auth/admin-only` | GET | Yes | Admin | Demo admin-only route |
| `/tax/calculate-income` | POST | Yes | Any | Calculate income tax |
| `/tax/calculate-gst` | POST | Yes | Any | Calculate GST |

---

## 🔍 What to Look For

### ✅ Success Indicators
- [ ] Health check returns success message
- [ ] Can register users with different roles
- [ ] Login returns JWT token
- [ ] Protected routes require authentication (401 without token)
- [ ] Admin routes block regular users (403)
- [ ] Admin routes allow admin users (200)
- [ ] Tax calculations return correct amounts
- [ ] GST calculations are accurate

### ❌ Common Issues
- **401 Unauthorized**: You forgot to authorize with token
- **403 Forbidden**: You're trying to access admin route as regular user (this is correct!)
- **422 Validation Error**: Check your request body format

---

## 📊 Automated Test Results

We also created automated tests. Run them with:
```bash
python tests/test_manual_tax.py
```

**Expected Output**:
```
Running Tax Calculation Verification...
Income: 500000, Tax: 0.00, Expected: 0.00
Income: 900000, Tax: 41600.00, Expected: 41600.00
Income: 1500000, Tax: 145600.00, Expected: 145600.00

✅ All Tax Tests Passed!
```

---

## 🎓 Key Learnings

### Phase 1: Authentication
- **JWT tokens** enable stateless authentication
- **OAuth2PasswordRequestForm** is FastAPI's standard for login
- Tokens expire after 30 minutes (configurable in .env)

### Phase 2: Tax Logic
- **Decimal** is used for all money calculations (never float!)
- Business logic is separated from API routes (`services/` folder)
- Tax slabs are configurable and versionable

### Phase 3: RBAC
- **Dependency Injection** makes role checking clean
- Schema changes without migrations are destructive (Phase 4 will fix this)
- Different roles enable different access levels

---

## 🚀 Next Steps

You've completed Phases 1-3! Next up:
- **Phase 4**: Database Migrations with Alembic (safe schema changes)
- **Phase 5**: SaaS Features (subscriptions, usage limits, billing)
- **Phase 6**: Production Readiness (Docker, CI/CD, deployment)

---

## 📝 Quick Reference

**Server URL**: http://127.0.0.1:8000
**Swagger UI**: http://127.0.0.1:8000/docs
**ReDoc**: http://127.0.0.1:8000/redoc

**Test Credentials**:
- Regular User: `user@example.com` / `password123`
- Admin User: `admin@example.com` / `admin123`

---

**Happy Testing! 🎉**

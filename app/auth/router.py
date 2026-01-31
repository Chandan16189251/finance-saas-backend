from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.deps import get_db, get_current_user, get_current_admin_user
from app.users.models import User
from app.users.schemas import UserCreate, UserResponse, Token
from app.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    
    Steps:
    1. Check if email already exists
    2. Hash the password (never store plain text!)
    3. Create user in database with specified role
    4. Return user info (without password)
    """
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        email=user.email,
        hashed_password=get_password_hash(user.password),
        role=user.role  # Store the role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user



@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Login endpoint - OAuth2 Password Flow.
    
    Why OAuth2PasswordRequestForm?
    - FastAPI standard for authentication
    - Works seamlessly with Swagger UI's "Authorize" button
    - Uses form data (not JSON): username + password
    
    Flow:
    1. User submits email (as username) + password
    2. Verify credentials against database
    3. Generate JWT token with user email in payload
    4. Return token to client
    
    Client then includes this token in future requests:
    Authorization: Bearer <token>
    """
    # Step 1: Find user by email (form_data.username contains the email)
    user = db.query(User).filter(User.email == form_data.username).first()
    
    # Step 2: Verify user exists and password is correct
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Step 3: Create JWT token
    # "sub" (subject) is a standard JWT claim for user identifier
    access_token = create_access_token(data={"sub": user.email})
    
    # Step 4: Return token
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """
    Protected route - requires valid JWT token.
    
    This endpoint demonstrates how to protect routes:
    - Depends(get_current_user) automatically validates the token
    - If token is invalid/expired, returns 401 Unauthorized
    - If valid, returns the authenticated user's info
    
    Test this endpoint:
    1. Login to get a token
    2. Click "Authorize" in Swagger UI and paste the token
    3. Call this endpoint - it should return your user info
    """
    return current_user


@router.get("/admin-only")
def admin_only_route(current_user: User = Depends(get_current_admin_user)):
    """
    Admin-only route - demonstrates Role-Based Access Control.
    
    This endpoint requires 'admin' role:
    - Regular users will get 403 Forbidden
    - Admins will get 200 OK with a success message
    
    Test this endpoint:
    1. Register a user with role="user" and try to access -> 403
    2. Register a user with role="admin" and try to access -> 200
    """
    return {
        "message": "Welcome, Admin!",
        "user": current_user.email,
        "role": current_user.role
    }



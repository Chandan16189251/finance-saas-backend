from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import SessionLocal
from app.users.models import User
from app.users.schemas import TokenData


# OAuth2 scheme: tells FastAPI where to look for the token
# tokenUrl is the endpoint that issues tokens (our /auth/login)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_db():
    """Database session dependency"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:
    """
    Dependency that validates JWT token and returns the current user.
    
    This is the core security mechanism:
    1. Extract token from Authorization header
    2. Decode and verify JWT signature
    3. Extract user email from token payload
    4. Fetch user from database
    5. Return user object (or raise 401 if any step fails)
    
    Usage: Add as dependency to any protected route
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode JWT token
        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm]
        )
        
        # Extract email from token payload
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
            
        token_data = TokenData(email=email)
        
    except JWTError:
        raise credentials_exception
    
    # Fetch user from database
    user = db.query(User).filter(User.email == token_data.email).first()
    
    if user is None:
        raise credentials_exception
        
    return user


async def get_current_admin_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Dependency that ensures the current user has 'admin' role.
    
    Usage: Add to routes that require admin access.
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user


async def get_current_auditor_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Dependency that ensures the current user has 'auditor' or 'admin' role.
    
    Usage: Add to routes that require auditor access.
    """
    if current_user.role not in ["auditor", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Auditor or Admin access required"
        )
    return current_user


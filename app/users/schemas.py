from pydantic import BaseModel, EmailStr
from typing import Optional


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: Optional[str] = "user"  # Default to "user" role


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# JWT Token Schemas
class Token(BaseModel):
    """Response schema for login endpoint"""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Internal schema for decoded JWT payload"""
    email: Optional[str] = None


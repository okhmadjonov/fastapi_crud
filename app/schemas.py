from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

# Base User schema - barcha schemalar uchun asos


class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None
    bio: Optional[str] = None

# User yaratish uchun schema - (POST so'rovi uchun)


class UserCreate(UserBase):
    pass

# User yangilash uchun schema - (PUT/PATCH so'rovi uchun)


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    full_name: Optional[str] = None
    bio: Optional[str] = None
    is_active: Optional[bool] = None

# Ma'lumotlar bazasidan o'qish uchun schema - (GET so'rovi uchun)


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True  # SQLAlchemy modeldan Pydantic modelga o'tish

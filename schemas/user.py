from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from config import settings




class UserLogin(BaseModel):
    login: str = Field(..., max_length=25)
    password: str = Field(..., min_length=6, max_length=128)

class UserUpdate(BaseModel):
    fullname: str = Field(..., min_length=2, max_length=30)
    phone: str = Field(..., max_length=20)

class UserResponse(BaseModel):
    fullname: Optional[str]
    phone: Optional[str]
    email: Optional[str] = Field(None)
    role: Optional[str] = Field(None)
    id: int
    created_at: datetime


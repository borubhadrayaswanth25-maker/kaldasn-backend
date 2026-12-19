from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class PrototypeRequestCreate(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    company: Optional[str] = None
    description: str


class PrototypeRequestOut(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None
    company: Optional[str] = None
    description: str
    image_paths: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

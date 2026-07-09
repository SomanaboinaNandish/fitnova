from pydantic import BaseModel, EmailStr
from typing import Optional


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[str] = "advisor"


class UserLogin(BaseModel):
    email: EmailStr
    password: str
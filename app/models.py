from pydantic import BaseModel
from typing import Optional


class SignupRequest(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None


class LoginRequest(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None


class ErrorResponse(BaseModel):
    error: str

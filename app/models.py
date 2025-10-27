# app/models.py
from typing import Optional
from sqlmodel import SQLModel, Field
from pydantic import BaseModel, constr

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    hashed_password: str

# validation: min 8 chars, max 72 (bcrypt limit)
class UserCreate(BaseModel):
    username: constr(strip_whitespace=True, min_length=3) # pyright: ignore[reportInvalidTypeForm]
    password: constr(min_length=8, max_length=72) # pyright: ignore[reportInvalidTypeForm]

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class Bike(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    make: str
    model: str
    year: int
    price: float

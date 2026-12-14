from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class Category(str, Enum):
    """category can only be one of these 3"""
    personal = "personal"
    work = "work"
    family = "family"


class ContactCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    email: str
    phone: Optional[str] = Field(default=None, min_length=10, max_length=15)
    category: Category

    @field_validator("email")
    @classmethod
    def email_must_have_at(cls, v):
        if "@" not in v:
            raise ValueError("must be a valid email address")
        return v


class ContactUpdate(BaseModel):
    """everything is optional so you can change just one field"""
    first_name: Optional[str] = Field(default=None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(default=None, min_length=1, max_length=50)
    email: Optional[str] = None
    phone: Optional[str] = Field(default=None, min_length=10, max_length=15)
    category: Optional[Category] = None

    @field_validator("email")
    @classmethod
    def email_must_have_at(cls, v):
        if v is not None and "@" not in v:
            raise ValueError("must be a valid email address")
        return v


class ContactResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    phone: Optional[str]
    category: Category
    created_at: str

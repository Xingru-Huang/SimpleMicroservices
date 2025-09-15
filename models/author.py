from __future__ import annotations

from typing import Optional
from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr


class AuthorBase(BaseModel):
    name: str = Field(
        ...,
        description="Full name of the author",
        json_schema_extra={"example": "Neil Postman"},
    )
    email: EmailStr = Field(
        ...,
        description="Primary email address.",
        json_schema_extra={"example": "neil.postman@example.com"},
    )
    birth_date: Optional[date] = Field(
        None,
        description="Date of birth (YYYY-MM-DD).",
        json_schema_extra={"example": "1931-03-08"},
    )
    nationality: str = Field(
        ...,
        description="Nationality of the author.",
        json_schema_extra={"example": "American"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Neil Postman",
                    "email": "neil.postman@example.com",
                    "birth_date": "1931-03-08",
                    "nationality": "American",
                }
            ]
        }
    }


class AuthorCreate(AuthorBase):
    """Creation payload for an Author."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Plato",
                    "email": "plato@example.com",
                    "birth_date": "-0427-01-01",
                    "nationality": "Greek",
                }
            ]
        }
    }


class AuthorUpdate(BaseModel):
    name: Optional[str] = Field(None, json_schema_extra={"example": "Socrates"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "socrates@example.com"})
    birth_date: Optional[date] = Field(None, json_schema_extra={"example": "-0470-01-01"})
    nationality: Optional[str] = Field(None, json_schema_extra={"example": "Greek"})

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"name": "Socrates"},
                {"email": "socrates@example.com"},
                {"birth_date": "-0470-01-01"},
                {"nationality": "Greek"},
            ]
        }
    }


class AuthorRead(AuthorBase):
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:00:00Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Neil Postman",
                    "email": "neil.postman@example.com",
                    "birth_date": "1931-03-08",
                    "nationality": "American",
                    "created_at": "2025-01-15T10:00:00Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }

from __future__ import annotations

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field


class BookBase(BaseModel):
    title: str = Field(
        ...,
        description="Title of the book.",
        json_schema_extra={"example": "Amusing Ourselves to Death"},
    )
    author: str = Field(
        ...,
        description="Name of the author.",
        json_schema_extra={"example": "Neil Postman"},
    )
    published_year: Optional[int] = Field(
        None,
        description="Publication year of the book.",
        json_schema_extra={"example": 1985},
    )
    type: str = Field(
        ...,
        description="Type of the book.",
        json_schema_extra={"example": "Fiction"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "Amusing Ourselves to Death",
                    "author": "Neil Postman",
                    "published_year": 1985,
                    "type": "Fiction",
                }
            ]
        }
    }


class BookCreate(BookBase):
    """Creation payload for a Book."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "The Republic",
                    "author": "Plato",
                    "published_year": -427,
                    "type": "Philosophy",
                },
            ]
        }
    }


class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, json_schema_extra={"example": "The Wisdom of Life"})
    author: Optional[str] = Field(None, json_schema_extra={"example": "Arthur Schopenhauer"})
    published_year: Optional[int] = Field(None, json_schema_extra={"example": 1851})
    type: Optional[str] = Field(None, json_schema_extra={"example": "Philosophy"})

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"title": "The Wisdom of Life"},
                {"author": "Arthur Schopenhauer"},
                {"published_year": 1851},
                {"type": "Philosophy"},
            ]
        }
    }


class BookRead(BookBase):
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
                    "title": "Amusing Ourselves to Death",
                    "author": "Neil Postman",
                    "published_year": 1985,
                    "type": "Fiction",
                    "created_at": "2025-01-15T10:00:00Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }

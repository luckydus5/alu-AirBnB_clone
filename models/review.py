#!/usr/bin/python3
"""Defines the Review class that inherits from BaseModel."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Represents a review left by a user for a place."""

    place_id = ""
    user_id = ""
    text = ""

#!/usr/bin/python3
"""Defines the Amenity class that inherits from BaseModel."""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """Represents an amenity that a place can offer."""

    name = ""

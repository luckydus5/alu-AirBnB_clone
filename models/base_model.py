#!/usr/bin/python3
"""Defines the BaseModel class used as the base for all AirBnB models."""
import uuid
from datetime import datetime


class BaseModel:
    """Base class that defines common attributes and methods for models."""

    def __init__(self, *args, **kwargs):
        """Initialize a new BaseModel instance.

        If kwargs is provided and not empty, recreate the instance from a
        dictionary representation. Otherwise create a new instance with a
        unique id and current timestamps, and register it with storage.
        """
        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if key in ("created_at", "updated_at") and isinstance(
                        value, str):
                    value = datetime.fromisoformat(value)
                setattr(self, key, value)
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = self.created_at
            from models import storage
            storage.new(self)

    def __str__(self):
        """Return the string representation of the BaseModel instance."""
        return "[{}] ({}) {}".format(
            self.__class__.__name__, self.id, self.__dict__)

    def save(self):
        """Update updated_at to the current datetime and persist storage."""
        self.updated_at = datetime.now()
        from models import storage
        storage.save()

    def to_dict(self):
        """Return a dictionary representation of the instance.

        Includes a __class__ key with the class name and converts
        created_at and updated_at to ISO format strings.
        """
        result = self.__dict__.copy()
        result["__class__"] = self.__class__.__name__
        if isinstance(result.get("created_at"), datetime):
            result["created_at"] = self.created_at.isoformat()
        if isinstance(result.get("updated_at"), datetime):
            result["updated_at"] = self.updated_at.isoformat()
        return result

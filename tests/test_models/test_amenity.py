#!/usr/bin/python3
"""Unit tests for the Amenity class."""
import unittest

from models.amenity import Amenity
from models.base_model import BaseModel


class TestAmenity(unittest.TestCase):
    """Tests for the Amenity class."""

    def test_inherits_from_base_model(self):
        """Amenity must inherit from BaseModel."""
        self.assertTrue(issubclass(Amenity, BaseModel))

    def test_default_attributes(self):
        """Amenity must define the expected default class attribute."""
        self.assertEqual(Amenity.name, "")

    def test_module_and_class_docs(self):
        """The amenity module and Amenity class must have docstrings."""
        import models.amenity as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(Amenity.__doc__)


if __name__ == "__main__":
    unittest.main()

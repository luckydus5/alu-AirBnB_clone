#!/usr/bin/python3
"""Unit tests for the Place class."""
import unittest

from models.base_model import BaseModel
from models.place import Place


class TestPlace(unittest.TestCase):
    """Tests for the Place class."""

    def test_inherits_from_base_model(self):
        """Place must inherit from BaseModel."""
        self.assertTrue(issubclass(Place, BaseModel))

    def test_default_string_attributes(self):
        """Place must define the expected default string attributes."""
        self.assertEqual(Place.city_id, "")
        self.assertEqual(Place.user_id, "")
        self.assertEqual(Place.name, "")
        self.assertEqual(Place.description, "")

    def test_default_numeric_attributes(self):
        """Place must define the expected default numeric attributes."""
        self.assertEqual(Place.number_rooms, 0)
        self.assertEqual(Place.number_bathrooms, 0)
        self.assertEqual(Place.max_guest, 0)
        self.assertEqual(Place.price_by_night, 0)
        self.assertEqual(Place.latitude, 0.0)
        self.assertEqual(Place.longitude, 0.0)

    def test_default_amenity_ids(self):
        """amenity_ids must default to an empty list."""
        self.assertEqual(Place.amenity_ids, [])

    def test_module_and_class_docs(self):
        """The place module and Place class must have docstrings."""
        import models.place as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(Place.__doc__)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Unit tests for the City class."""
import unittest

from models.base_model import BaseModel
from models.city import City


class TestCity(unittest.TestCase):
    """Tests for the City class."""

    def test_inherits_from_base_model(self):
        """City must inherit from BaseModel."""
        self.assertTrue(issubclass(City, BaseModel))

    def test_default_attributes(self):
        """City must define the expected default class attributes."""
        self.assertEqual(City.state_id, "")
        self.assertEqual(City.name, "")

    def test_module_and_class_docs(self):
        """The city module and City class must have docstrings."""
        import models.city as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(City.__doc__)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Unit tests for the Review class."""
import unittest

from models.base_model import BaseModel
from models.review import Review


class TestReview(unittest.TestCase):
    """Tests for the Review class."""

    def test_inherits_from_base_model(self):
        """Review must inherit from BaseModel."""
        self.assertTrue(issubclass(Review, BaseModel))

    def test_default_attributes(self):
        """Review must define the expected default class attributes."""
        self.assertEqual(Review.place_id, "")
        self.assertEqual(Review.user_id, "")
        self.assertEqual(Review.text, "")

    def test_module_and_class_docs(self):
        """The review module and Review class must have docstrings."""
        import models.review as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(Review.__doc__)


if __name__ == "__main__":
    unittest.main()

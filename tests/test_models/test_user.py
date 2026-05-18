#!/usr/bin/python3
"""Unit tests for the User class."""
import unittest

from models.base_model import BaseModel
from models.user import User


class TestUser(unittest.TestCase):
    """Tests for the User class."""

    def test_inherits_from_base_model(self):
        """User must inherit from BaseModel."""
        self.assertTrue(issubclass(User, BaseModel))

    def test_default_class_attributes(self):
        """User must define the expected default class attributes."""
        self.assertEqual(User.email, "")
        self.assertEqual(User.password, "")
        self.assertEqual(User.first_name, "")
        self.assertEqual(User.last_name, "")

    def test_instance_attributes_are_independent(self):
        """Setting instance attributes must not affect class defaults."""
        user = User()
        user.email = "a@b.com"
        self.assertEqual(user.email, "a@b.com")
        self.assertEqual(User.email, "")

    def test_module_and_class_docs(self):
        """The user module and User class must have docstrings."""
        import models.user as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(User.__doc__)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Unit tests for the State class."""
import unittest

from models.base_model import BaseModel
from models.state import State


class TestState(unittest.TestCase):
    """Tests for the State class."""

    def test_inherits_from_base_model(self):
        """State must inherit from BaseModel."""
        self.assertTrue(issubclass(State, BaseModel))

    def test_default_attributes(self):
        """State must define the expected default class attribute."""
        self.assertEqual(State.name, "")

    def test_module_and_class_docs(self):
        """The state module and State class must have docstrings."""
        import models.state as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(State.__doc__)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Unit tests for the FileStorage engine."""
import json
import os
import unittest

from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models.user import User


class TestFileStorage(unittest.TestCase):
    """Tests for the FileStorage class."""

    def setUp(self):
        """Reset storage state and remove the JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup any persisted JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_all_returns_dict(self):
        """all must return the __objects dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new_adds_object_with_correct_key(self):
        """new must store the object under <class>.<id>."""
        obj = BaseModel()
        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, storage.all())
        self.assertIs(storage.all()[key], obj)

    def test_save_creates_file(self):
        """save must create the JSON file on disk."""
        BaseModel()
        storage.save()
        self.assertTrue(os.path.exists("file.json"))

    def test_save_writes_valid_json(self):
        """save must write valid JSON that contains the object's key."""
        obj = BaseModel()
        storage.save()
        with open("file.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        self.assertIn("BaseModel.{}".format(obj.id), data)

    def test_reload_restores_objects(self):
        """reload must restore previously serialized objects."""
        obj = User()
        obj.email = "test@example.com"
        storage.save()
        obj_id = obj.id
        FileStorage._FileStorage__objects = {}
        storage.reload()
        key = "User.{}".format(obj_id)
        self.assertIn(key, storage.all())
        self.assertEqual(storage.all()[key].email, "test@example.com")

    def test_reload_without_file_does_not_raise(self):
        """reload must silently no-op if the JSON file is missing."""
        if os.path.exists("file.json"):
            os.remove("file.json")
        try:
            storage.reload()
        except Exception as exc:
            self.fail("reload raised an exception: {}".format(exc))

    def test_module_and_class_docs(self):
        """The engine module and FileStorage class must have docstrings."""
        import models.engine.file_storage as module
        self.assertIsNotNone(module.__doc__)
        self.assertIsNotNone(FileStorage.__doc__)


if __name__ == "__main__":
    unittest.main()

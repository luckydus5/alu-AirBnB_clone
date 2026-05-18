#!/usr/bin/python3
"""Unit tests for the BaseModel class."""
import os
import time
import unittest
from datetime import datetime

from models import storage
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage


class TestBaseModelInstance(unittest.TestCase):
    """Tests for the construction and attributes of BaseModel."""

    def setUp(self):
        """Reset storage and remove any persisted file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup persisted JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_id_is_string(self):
        """A new BaseModel id must be a string."""
        obj = BaseModel()
        self.assertIsInstance(obj.id, str)

    def test_ids_are_unique(self):
        """Two BaseModel instances must have different ids."""
        a = BaseModel()
        b = BaseModel()
        self.assertNotEqual(a.id, b.id)

    def test_created_and_updated_at_are_datetimes(self):
        """created_at and updated_at must be datetime objects."""
        obj = BaseModel()
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_str_representation(self):
        """__str__ must follow the [<class>] (<id>) <dict> pattern."""
        obj = BaseModel()
        expected = "[BaseModel] ({}) {}".format(obj.id, obj.__dict__)
        self.assertEqual(str(obj), expected)

    def test_new_instance_registered_in_storage(self):
        """A newly created BaseModel must appear in storage."""
        obj = BaseModel()
        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, storage.all())


class TestBaseModelSave(unittest.TestCase):
    """Tests for the BaseModel.save method."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup persisted JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_save_updates_updated_at(self):
        """save must update the updated_at attribute."""
        obj = BaseModel()
        original = obj.updated_at
        time.sleep(0.01)
        obj.save()
        self.assertGreater(obj.updated_at, original)

    def test_save_writes_to_file(self):
        """save must persist objects to the JSON file."""
        obj = BaseModel()
        obj.save()
        self.assertTrue(os.path.exists("file.json"))


class TestBaseModelToDict(unittest.TestCase):
    """Tests for the BaseModel.to_dict method."""

    def setUp(self):
        """Reset storage before each test."""
        FileStorage._FileStorage__objects = {}

    def test_to_dict_has_class_key(self):
        """to_dict must include a __class__ key with the class name."""
        obj = BaseModel()
        d = obj.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")

    def test_to_dict_dates_are_iso_strings(self):
        """to_dict must serialize datetimes to ISO format strings."""
        obj = BaseModel()
        d = obj.to_dict()
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)
        self.assertEqual(d["created_at"], obj.created_at.isoformat())

    def test_to_dict_returns_a_copy(self):
        """to_dict must not mutate the instance __dict__."""
        obj = BaseModel()
        d = obj.to_dict()
        d["extra"] = "x"
        self.assertNotIn("extra", obj.__dict__)


class TestBaseModelFromDict(unittest.TestCase):
    """Tests for recreating a BaseModel from a dictionary."""

    def setUp(self):
        """Reset storage before each test."""
        FileStorage._FileStorage__objects = {}

    def test_recreate_from_dict(self):
        """A BaseModel built from to_dict must equal the original."""
        original = BaseModel()
        original.name = "demo"
        original.my_number = 42
        clone = BaseModel(**original.to_dict())
        self.assertEqual(clone.id, original.id)
        self.assertEqual(clone.name, "demo")
        self.assertEqual(clone.my_number, 42)
        self.assertIsInstance(clone.created_at, datetime)
        self.assertEqual(clone.created_at, original.created_at)
        self.assertIsNot(clone, original)

    def test_class_key_not_set_as_attribute(self):
        """The __class__ entry in kwargs must not become an attribute."""
        obj = BaseModel(**BaseModel().to_dict())
        self.assertNotIn("__class__", obj.__dict__)

    def test_from_dict_not_added_to_storage(self):
        """Recreating from kwargs must not register the instance again."""
        original = BaseModel()
        FileStorage._FileStorage__objects = {}
        BaseModel(**original.to_dict())
        self.assertEqual(storage.all(), {})


class TestBaseModelDocs(unittest.TestCase):
    """Documentation tests for BaseModel."""

    def test_module_doc(self):
        """The base_model module must have a docstring."""
        import models.base_model as module
        self.assertIsNotNone(module.__doc__)

    def test_class_doc(self):
        """BaseModel must have a docstring."""
        self.assertIsNotNone(BaseModel.__doc__)

    def test_methods_have_docs(self):
        """Public BaseModel methods must have docstrings."""
        for name in ("__init__", "__str__", "save", "to_dict"):
            self.assertIsNotNone(getattr(BaseModel, name).__doc__)


if __name__ == "__main__":
    unittest.main()

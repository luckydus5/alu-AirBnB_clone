#!/usr/bin/python3
"""Defines the FileStorage class for JSON-file-backed object persistence."""
import json
import os


class FileStorage:
    """Serialize instances to a JSON file and deserialize them back.

    Private class attributes:
        __file_path: path to the JSON file where objects are persisted.
        __objects: dictionary of stored objects keyed by ``<class name>.id``.
    """

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """Return the dictionary of all stored objects."""
        return FileStorage.__objects

    def new(self, obj):
        """Register ``obj`` in __objects using the key ``<class name>.id``."""
        key = "{}.{}".format(type(obj).__name__, obj.id)
        FileStorage.__objects[key] = obj

    def save(self):
        """Serialize __objects to the JSON file at __file_path."""
        serializable = {
            key: obj.to_dict() for key, obj in FileStorage.__objects.items()
        }
        with open(FileStorage.__file_path, "w", encoding="utf-8") as f:
            json.dump(serializable, f)

    def reload(self):
        """Deserialize the JSON file to __objects if the file exists."""
        if not os.path.exists(FileStorage.__file_path):
            return
        from models.base_model import BaseModel
        from models.user import User
        from models.state import State
        from models.city import City
        from models.amenity import Amenity
        from models.place import Place
        from models.review import Review

        classes = {
            "BaseModel": BaseModel,
            "User": User,
            "State": State,
            "City": City,
            "Amenity": Amenity,
            "Place": Place,
            "Review": Review,
        }
        try:
            with open(FileStorage.__file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError):
            return
        for key, value in data.items():
            cls_name = value.get("__class__")
            cls = classes.get(cls_name)
            if cls is None:
                continue
            FileStorage.__objects[key] = cls(**value)

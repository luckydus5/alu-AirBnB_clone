#!/usr/bin/python3
"""Unit tests for the HBNBCommand command interpreter."""
import io
import os
import unittest
from contextlib import redirect_stdout

from console import HBNBCommand
from models.engine.file_storage import FileStorage


def run_cmd(line):
    """Run a single console command and return its captured stdout."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        HBNBCommand().onecmd(line)
    return buf.getvalue()


class TestConsoleBasics(unittest.TestCase):
    """Tests for basic console behaviors (prompt, help, quit, EOF)."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup the JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_prompt(self):
        """The prompt must be '(hbnb) '."""
        self.assertEqual(HBNBCommand.prompt, "(hbnb) ")

    def test_quit_returns_true(self):
        """quit must return True to terminate the cmdloop."""
        self.assertTrue(HBNBCommand().onecmd("quit"))

    def test_eof_returns_true(self):
        """EOF must return True to terminate the cmdloop."""
        self.assertTrue(HBNBCommand().onecmd("EOF"))

    def test_emptyline_produces_no_output(self):
        """An empty line must not produce any output."""
        self.assertEqual(run_cmd(""), "")


class TestConsoleCreate(unittest.TestCase):
    """Tests for the create command."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup the JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_create_missing_class(self):
        """create without a class name must print the missing-class error."""
        self.assertEqual(run_cmd("create"), "** class name missing **\n")

    def test_create_unknown_class(self):
        """create with an unknown class must print the doesn't-exist error."""
        self.assertEqual(
            run_cmd("create Foo"), "** class doesn't exist **\n")

    def test_create_base_model_prints_id_and_stores(self):
        """create BaseModel must print a new id and register the object."""
        output = run_cmd("create BaseModel").strip()
        self.assertTrue(output)
        self.assertIn("BaseModel.{}".format(output),
                      FileStorage._FileStorage__objects)


class TestConsoleShow(unittest.TestCase):
    """Tests for the show command."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup the JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_show_missing_class(self):
        """show without a class name must print the missing-class error."""
        self.assertEqual(run_cmd("show"), "** class name missing **\n")

    def test_show_unknown_class(self):
        """show with an unknown class must print the doesn't-exist error."""
        self.assertEqual(
            run_cmd("show Foo"), "** class doesn't exist **\n")

    def test_show_missing_id(self):
        """show with a valid class but no id must print the missing-id error."""
        self.assertEqual(
            run_cmd("show BaseModel"), "** instance id missing **\n")

    def test_show_no_instance(self):
        """show with an unknown id must print no-instance-found."""
        self.assertEqual(
            run_cmd("show BaseModel nope"), "** no instance found **\n")

    def test_show_existing_instance(self):
        """show with a valid id must print the instance string."""
        new_id = run_cmd("create BaseModel").strip()
        out = run_cmd("show BaseModel {}".format(new_id))
        self.assertIn(new_id, out)
        self.assertTrue(out.startswith("[BaseModel]"))


class TestConsoleDestroy(unittest.TestCase):
    """Tests for the destroy command."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup the JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_destroy_missing_class(self):
        """destroy without a class must print the missing-class error."""
        self.assertEqual(run_cmd("destroy"), "** class name missing **\n")

    def test_destroy_unknown_class(self):
        """destroy with an unknown class must print doesn't-exist."""
        self.assertEqual(
            run_cmd("destroy Foo"), "** class doesn't exist **\n")

    def test_destroy_missing_id(self):
        """destroy without an id must print missing-id."""
        self.assertEqual(
            run_cmd("destroy BaseModel"), "** instance id missing **\n")

    def test_destroy_no_instance(self):
        """destroy with an unknown id must print no-instance-found."""
        self.assertEqual(
            run_cmd("destroy BaseModel nope"),
            "** no instance found **\n")

    def test_destroy_existing(self):
        """destroy must remove the instance from storage."""
        new_id = run_cmd("create BaseModel").strip()
        run_cmd("destroy BaseModel {}".format(new_id))
        self.assertNotIn(
            "BaseModel.{}".format(new_id),
            FileStorage._FileStorage__objects)


class TestConsoleAll(unittest.TestCase):
    """Tests for the all command."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup the JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_all_unknown_class(self):
        """all with an unknown class must print doesn't-exist."""
        self.assertEqual(run_cmd("all Foo"), "** class doesn't exist **\n")

    def test_all_without_class_returns_list(self):
        """all without a class must print a list (possibly empty)."""
        out = run_cmd("all").strip()
        self.assertTrue(out.startswith("[") and out.endswith("]"))

    def test_all_with_class_filters(self):
        """all <Class> must include only that class's instances."""
        run_cmd("create BaseModel")
        run_cmd("create User")
        out = run_cmd("all User")
        self.assertIn("[User]", out)
        self.assertNotIn("[BaseModel]", out)


class TestConsoleUpdate(unittest.TestCase):
    """Tests for the update command."""

    def setUp(self):
        """Reset storage and JSON file before each test."""
        FileStorage._FileStorage__objects = {}
        if os.path.exists("file.json"):
            os.remove("file.json")

    def tearDown(self):
        """Cleanup the JSON file after each test."""
        if os.path.exists("file.json"):
            os.remove("file.json")

    def test_update_missing_class(self):
        """update without a class must print missing-class."""
        self.assertEqual(run_cmd("update"), "** class name missing **\n")

    def test_update_unknown_class(self):
        """update with an unknown class must print doesn't-exist."""
        self.assertEqual(
            run_cmd("update Foo"), "** class doesn't exist **\n")

    def test_update_missing_id(self):
        """update without an id must print missing-id."""
        self.assertEqual(
            run_cmd("update BaseModel"), "** instance id missing **\n")

    def test_update_no_instance(self):
        """update with an unknown id must print no-instance-found."""
        self.assertEqual(
            run_cmd("update BaseModel nope"),
            "** no instance found **\n")

    def test_update_missing_attribute(self):
        """update without an attribute name must print missing-attr."""
        new_id = run_cmd("create BaseModel").strip()
        self.assertEqual(
            run_cmd("update BaseModel {}".format(new_id)),
            "** attribute name missing **\n")

    def test_update_missing_value(self):
        """update without a value must print missing-value."""
        new_id = run_cmd("create BaseModel").strip()
        self.assertEqual(
            run_cmd("update BaseModel {} name".format(new_id)),
            "** value missing **\n")

    def test_update_sets_attribute(self):
        """update must set the requested attribute on the instance."""
        new_id = run_cmd("create BaseModel").strip()
        run_cmd('update BaseModel {} name "Hello"'.format(new_id))
        obj = FileStorage._FileStorage__objects[
            "BaseModel.{}".format(new_id)]
        self.assertEqual(obj.name, "Hello")


if __name__ == "__main__":
    unittest.main()

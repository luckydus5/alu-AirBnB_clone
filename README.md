# AirBnB clone - The console

## Project description

This is the first step of the AirBnB clone project. The goal of this stage is
to lay the foundation for the full web application by:

- defining a `BaseModel` parent class that handles initialization,
  serialization, and deserialization of every other model;
- implementing the AirBnB-specific models (`User`, `State`, `City`,
  `Amenity`, `Place`, `Review`) that all inherit from `BaseModel`;
- providing a simple file-based storage engine (`FileStorage`) that persists
  instances to a JSON file and reloads them on startup;
- exposing a command-line interpreter (`console.py`) to create, retrieve,
  update, and destroy these objects interactively or via a pipe.

The flow of serialization/deserialization is:

```
<class>  ->  to_dict()  ->  <dict>  ->  JSON dump  ->  <str>  ->  file
file  ->  <str>  ->  JSON load  ->  <dict>  ->  <class>
```

## Project structure

```
.
├── AUTHORS
├── README.md
├── console.py
├── models/
│   ├── __init__.py
│   ├── base_model.py
│   ├── user.py
│   ├── state.py
│   ├── city.py
│   ├── amenity.py
│   ├── place.py
│   ├── review.py
│   └── engine/
│       ├── __init__.py
│       └── file_storage.py
└── tests/
    ├── __init__.py
    ├── test_console.py
    └── test_models/
        ├── __init__.py
        ├── test_amenity.py
        ├── test_base_model.py
        ├── test_city.py
        ├── test_place.py
        ├── test_review.py
        ├── test_state.py
        ├── test_user.py
        └── test_engine/
            ├── __init__.py
            └── test_file_storage.py
```

## The command interpreter

### How to start it

The interpreter is the executable `console.py` at the root of the
repository. After cloning the repo, give it execute permissions (already
shipped with the repository) and launch it:

```
$ ./console.py
(hbnb)
```

It also works in non-interactive mode:

```
$ echo "help" | ./console.py
```

### How to use it

Inside the prompt, type `help` to see the available commands, or `help
<command>` for the documentation of a specific command. The supported
commands are:

| Command | Description |
|---------|-------------|
| `create <Class>` | Create a new instance of `<Class>`, save it, and print its id. |
| `show <Class> <id>` | Print the string representation of one instance. |
| `destroy <Class> <id>` | Delete the instance and persist the change. |
| `all [<Class>]` | Print all instances, optionally filtered by class. |
| `update <Class> <id> <attribute> "<value>"` | Set or update one attribute. |
| `quit` / `EOF` | Exit the interpreter. |

The supported classes are: `BaseModel`, `User`, `State`, `City`, `Amenity`,
`Place`, `Review`.

### Examples

```
$ ./console.py
(hbnb) create User
49faff9a-6318-451f-87b6-910505c55907
(hbnb) show User 49faff9a-6318-451f-87b6-910505c55907
[User] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-...', ...}
(hbnb) update User 49faff9a-6318-451f-87b6-910505c55907 first_name "Betty"
(hbnb) all User
["[User] (49faff9a-...) {'first_name': 'Betty', ...}"]
(hbnb) destroy User 49faff9a-6318-451f-87b6-910505c55907
(hbnb) quit
$
```

## Running the tests

```
$ python3 -m unittest discover tests
```

Or run a single file:

```
$ python3 -m unittest tests/test_models/test_base_model.py
```

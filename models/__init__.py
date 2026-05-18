"""Models package; initializes the shared FileStorage instance ``storage``."""
from models.engine.file_storage import FileStorage


storage = FileStorage()
storage.reload()

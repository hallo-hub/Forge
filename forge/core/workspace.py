"""Gemeinsamer Zustand: aktueller Projektordner und Datei-Öffnen (ohne Qt)."""
from pathlib import Path


class Workspace:
    def __init__(self):
        self.root = Path.cwd()
        self._root_listeners, self._file_listeners = [], []

    def on_root(self, callback):
        self._root_listeners.append(callback)

    def on_open_file(self, callback):
        self._file_listeners.append(callback)

    def set_root(self, path):
        path = Path(path)
        if not path.is_dir():
            raise NotADirectoryError(str(path))
        self.root = path
        for callback in self._root_listeners:
            callback(path)

    def open_file(self, path):
        for callback in self._file_listeners:
            callback(Path(path))

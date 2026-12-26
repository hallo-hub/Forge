import logging
import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
widgets = pytest.importorskip("PySide6.QtWidgets")

from forge.core.config import Config
from forge.core.module import Context, ModuleRegistry
from forge.core.projects import ProjectStore
from forge.modules import ALL_MODULES
from forge.ui.main_window import MainWindow


def test_all_modules_load_and_editor_keeps_line_endings(tmp_path):
    app = widgets.QApplication.instance() or widgets.QApplication([])
    registry = ModuleRegistry()
    for module in ALL_MODULES:
        registry.register(module())
    context = Context(Config(tmp_path / "c.json"), logging.getLogger("test"))
    window = MainWindow(registry, context)
    assert window.nav.count() == 12
    file = tmp_path / "a.py"
    file.write_bytes(b"x = 1\r\n")
    context.workspace.open_file(file)
    editor = window.pages.currentWidget()
    assert editor.save() and file.read_bytes() == b"x = 1\r\n"
    window.close()


def test_project_store(tmp_path):
    store = ProjectStore(tmp_path / "p.db")
    store.add(tmp_path)
    store.add(tmp_path)
    assert len(store.all()) == 1
    store.remove(store.all()[0][1])
    assert store.all() == []


def test_highlighter_handles_python_file(tmp_path):
    app = widgets.QApplication.instance() or widgets.QApplication([])
    from forge.modules.files import Editor
    editor = Editor(Context(Config(tmp_path / "c.json"), logging.getLogger("test")))
    file = tmp_path / "a.py"
    file.write_text("def f():  # 😀 'x'\n    return 1\n", encoding="utf-8")
    editor.load(file)
    assert editor.highlighter.enabled and not editor.text.document().isModified()

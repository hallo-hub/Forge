import logging
import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
widgets = pytest.importorskip("PySide6.QtWidgets")

from forge.core.config import Config
from forge.core.module import Context, ModuleRegistry
from forge.modules.dashboard import DashboardModule
from forge.ui.main_window import MainWindow


def test_window_shows_dashboard_and_saves_size(tmp_path):
    app = widgets.QApplication.instance() or widgets.QApplication([])
    registry = ModuleRegistry()
    registry.register(DashboardModule())
    context = Context(Config(tmp_path / "c.json"), logging.getLogger("test"))
    window = MainWindow(registry, context)
    window.show()
    assert window.nav.item(0).text() == "Dashboard"
    window.close()
    assert (tmp_path / "c.json").exists()

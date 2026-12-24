import sys

from PySide6.QtWidgets import QApplication

from .core.config import Config, default_dir
from .core.log import setup_logging
from .core.module import Context, ModuleRegistry
from .modules.dashboard import DashboardModule
from .ui.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    config = Config(default_dir() / "config.json")
    logger = setup_logging(default_dir(), config.get("log_level"))
    registry = ModuleRegistry()
    registry.register(DashboardModule())
    window = MainWindow(registry, Context(config, logger))
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())

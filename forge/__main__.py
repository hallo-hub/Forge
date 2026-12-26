import sys

from PySide6.QtWidgets import QApplication

from .core.config import Config, default_dir
from .core.log import setup_logging
from .core.module import Context, ModuleRegistry
from .core.extensions import load_extensions
from .modules import ALL_MODULES
from .ui.main_window import MainWindow
from .ui.theme import STYLE


def main() -> int:
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLE)
    config = Config(default_dir() / "config.json")
    logger = setup_logging(default_dir(), config.get("log_level"))
    registry = ModuleRegistry()
    for module in ALL_MODULES:
        registry.register(module())
    if config.get("extensions_enabled") is True:
        load_extensions(default_dir() / "extensions", registry, logger)
    window = MainWindow(registry, Context(config, logger))
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())

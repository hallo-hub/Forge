from PySide6.QtWidgets import QHBoxLayout, QListWidget, QMainWindow, QStackedWidget, QWidget

from ..core.module import Context, ModuleRegistry


class MainWindow(QMainWindow):
    def __init__(self, registry: ModuleRegistry, context: Context):
        super().__init__()
        self.context = context
        self.setWindowTitle("FORGE")
        self.resize(context.config.get("window_width"), context.config.get("window_height"))
        self.nav = QListWidget()
        self.nav.setFixedWidth(200)
        self.pages = QStackedWidget()
        for module in registry.all():
            try:
                widget = module.create_widget(context)
            except Exception:
                context.logger.exception("Modul %s konnte nicht geladen werden", module.id)
                continue
            self.nav.addItem(module.title)
            self.pages.addWidget(widget)
        self.nav.currentRowChanged.connect(self.pages.setCurrentIndex)
        self.nav.setCurrentRow(0)
        root = QWidget()
        layout = QHBoxLayout(root)
        layout.addWidget(self.nav)
        layout.addWidget(self.pages, 1)
        self.setCentralWidget(root)

    def closeEvent(self, event):
        self.context.config.set("window_width", self.width())
        self.context.config.set("window_height", self.height())
        try:
            self.context.config.save()
        except OSError:
            self.context.logger.exception("Konfiguration nicht gespeichert")
        super().closeEvent(event)

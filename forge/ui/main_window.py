from PySide6.QtWidgets import (QFileDialog, QHBoxLayout, QLabel, QListWidget, QMainWindow,
                               QStackedWidget, QWidget)

from ..core.module import Context, ModuleRegistry


class MainWindow(QMainWindow):
    def __init__(self, registry: ModuleRegistry, context: Context):
        super().__init__()
        self.context = context
        self.setWindowTitle("FORGE")
        self.resize(context.config.get("window_width"), context.config.get("window_height"))
        self.nav = QListWidget()
        self.nav.setObjectName("nav")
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
        context.workspace.on_open_file(self.show_editor)
        root = QWidget()
        layout = QHBoxLayout(root)
        layout.addWidget(self.nav)
        layout.addWidget(self.pages, 1)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setCentralWidget(root)
        self._build_menu()
        folder = QLabel(str(context.workspace.root))
        context.workspace.on_root(lambda path: folder.setText(str(path)))
        self.statusBar().addWidget(folder)

    def _build_menu(self):
        file_menu = self.menuBar().addMenu("&Datei")
        file_menu.addAction("Datei öffnen…", "Ctrl+O", self._open_file)
        file_menu.addAction("Ordner öffnen…", self._open_folder)
        file_menu.addAction("Beenden", self.close)
        view = self.menuBar().addMenu("&Ansicht")
        for row in range(self.nav.count()):
            view.addAction(self.nav.item(row).text(), lambda r=row: self.nav.setCurrentRow(r))

    def _open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Datei öffnen", str(self.context.workspace.root))
        if path:
            self.context.workspace.open_file(path)

    def _open_folder(self):
        path = QFileDialog.getExistingDirectory(self, "Ordner öffnen", str(self.context.workspace.root))
        if path:
            self.context.workspace.set_root(path)

    def show_editor(self, _path):
        for row in range(self.nav.count()):
            if self.nav.item(row).text() == "Code Studio":
                self.nav.setCurrentRow(row)

    def closeEvent(self, event):
        for index in range(self.pages.count()):
            can_close = getattr(self.pages.widget(index), "can_close", None)
            if can_close and not can_close():
                event.ignore()
                return
        self.context.config.set("window_width", self.width())
        self.context.config.set("window_height", self.height())
        try:
            self.context.config.save()
        except OSError:
            self.context.logger.exception("Konfiguration nicht gespeichert")
        super().closeEvent(event)

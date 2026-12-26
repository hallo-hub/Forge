"""File Explorer und Code Studio."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QKeySequence, QShortcut
from PySide6.QtWidgets import (QFileSystemModel, QLabel, QMessageBox,
                               QPushButton, QTabWidget, QTreeView, QVBoxLayout, QWidget)

from ..core.module import ForgeModule
from ..ui.code_edit import CodeEdit
from ..ui.highlighter import PythonHighlighter


class ExplorerModule(ForgeModule):
    id, title = "explorer", "File Explorer"

    def create_widget(self, context):
        model, tree = QFileSystemModel(), QTreeView()
        tree.setModel(model)
        model.setParent(tree)

        def show(root):
            tree.setRootIndex(model.setRootPath(str(root)))

        def opened(index):
            if not model.isDir(index):
                context.workspace.open_file(model.filePath(index))

        show(context.workspace.root)
        context.workspace.on_root(show)
        tree.doubleClicked.connect(opened)
        tree.setColumnWidth(0, 350)
        return tree


class Editor(QWidget):
    def __init__(self, context):
        super().__init__()
        self.context, self.path = context, None
        self.label = QLabel("Keine Datei (im File Explorer doppelklicken)")
        self.text = CodeEdit()
        self.text.setFont(QFont("Consolas", 10))
        self.text.setEnabled(False)
        self.highlighter = PythonHighlighter(self.text.document())
        button = QPushButton("Speichern (Strg+S)")
        button.clicked.connect(self.save)
        QShortcut(QKeySequence.StandardKey.Save, self, self.save,
                  context=Qt.ShortcutContext.WidgetWithChildrenShortcut)
        layout = QVBoxLayout(self)
        for widget in (self.label, self.text, button):
            layout.addWidget(widget)

    def load(self, path):
        if not self.can_close():
            return
        try:
            if path.stat().st_size > 2_000_000:
                raise ValueError("Datei ist größer als 2 MB")
            content = path.read_bytes().decode("utf-8")
        except (OSError, ValueError) as error:
            QMessageBox.warning(self, "Öffnen nicht möglich", str(error))
            return
        self.newline = "\r\n" if "\r\n" in content else "\n"
        self.path = path
        self.highlighter.enabled = path.suffix.lower() in (".py", ".pyw")
        self.text.setPlainText(content.replace("\r\n", "\n"))
        self.text.setEnabled(True)
        self.text.document().setModified(False)
        self.label.setText(str(path))

    def save(self):
        if not self.path:
            return False
        try:
            data = self.text.toPlainText().replace("\n", self.newline)
            self.path.write_bytes(data.encode("utf-8"))
        except OSError as error:
            QMessageBox.warning(self, "Speichern fehlgeschlagen", str(error))
            return False
        self.text.document().setModified(False)
        return True

    def can_close(self):
        if not self.text.document().isModified():
            return True
        buttons = QMessageBox.StandardButton
        choice = QMessageBox.question(self, "Ungespeichert", "Änderungen speichern?",
                                      buttons.Save | buttons.Discard | buttons.Cancel)
        if choice == buttons.Save:
            return self.save()
        if choice == buttons.Discard:
            self.text.document().setModified(False)
            return True
        return False


class Studio(QTabWidget):
    """Mehrere Editoren als Tabs."""
    def __init__(self, context):
        super().__init__()
        self.context = context
        self.setTabsClosable(True)
        self.setDocumentMode(True)
        self.tabCloseRequested.connect(self.close_tab)
        context.workspace.on_open_file(self.open)

    def open(self, path):
        for index in range(self.count()):
            if self.widget(index).path == path:
                self.setCurrentIndex(index)
                return
        editor = Editor(self.context)
        editor.load(path)
        if editor.path is None:
            editor.deleteLater()
            return
        self.setCurrentIndex(self.addTab(editor, path.name))
        editor.text.document().modificationChanged.connect(
            lambda changed: self.setTabText(self.indexOf(editor), path.name + (" •" if changed else "")))

    def save(self):
        editor = self.currentWidget()
        return editor.save() if editor else False

    def close_tab(self, index):
        editor = self.widget(index)
        if editor.can_close():
            self.removeTab(index)
            editor.deleteLater()

    def can_close(self):
        return all(self.widget(i).can_close() for i in range(self.count()))


class CodeModule(ForgeModule):
    id, title = "code", "Code Studio"

    def create_widget(self, context):
        return Studio(context)

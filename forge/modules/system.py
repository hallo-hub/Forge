"""Projects, Debug Center, Extensions, FORGE AI und Settings."""
from PySide6.QtWidgets import (QCheckBox, QComboBox, QFileDialog, QFormLayout, QLabel, QListWidget,
                               QPlainTextEdit, QPushButton, QVBoxLayout, QWidget)

from ..core.module import ForgeModule
from ..core.projects import ProjectStore


def panel(*widgets):
    page = QWidget()
    layout = QVBoxLayout(page)
    for widget in widgets:
        layout.addWidget(widget)
    return page


def button(text, slot):
    widget = QPushButton(text)
    widget.clicked.connect(lambda _=False: slot())
    return widget


class ProjectsModule(ForgeModule):
    id, title = "projects", "Project Manager"

    def create_widget(self, context):
        store = ProjectStore(context.config.path.parent / "forge.db")
        items, current = QListWidget(), QLabel()

        def refresh():
            items.clear()
            items.addItems([path for _, path in store.all()])
            current.setText(f"Aktiv: {context.workspace.root}")

        def activate(path):
            try:
                context.workspace.set_root(path)
            except OSError:
                current.setText(f"Ordner fehlt: {path}")
                return
            current.setText(f"Aktiv: {path}")

        def add():
            path = QFileDialog.getExistingDirectory(items, "Projektordner")
            if path:
                store.add(path)
                refresh()
                activate(path)

        def remove():
            if items.currentItem():
                store.remove(items.currentItem().text())
                refresh()

        items.itemDoubleClicked.connect(lambda item: activate(item.text()))
        refresh()
        return panel(current, items, button("Ordner hinzufügen", add),
                     button("Aus Liste entfernen", remove))


class DebugModule(ForgeModule):
    id, title = "debug", "Debug Center"

    def create_widget(self, context):
        view = QPlainTextEdit(readOnly=True)

        def reload():
            log = context.config.path.parent / "forge.log"
            text = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
            view.setPlainText(text[-50_000:] or "Noch keine Einträge.")

        reload()
        return panel(view, button("Log neu laden", reload))


class ExtensionsModule(ForgeModule):
    id, title = "extensions", "Extension Manager"

    def create_widget(self, context):
        folder = context.config.path.parent / "extensions"
        folder.mkdir(parents=True, exist_ok=True)
        box = QCheckBox("Erweiterungen laden (führt fremden Code aus, gilt nach Neustart)")
        box.setChecked(context.config.get("extensions_enabled") is True)

        def toggle(on):
            context.config.set("extensions_enabled", on)
            context.config.save()

        box.toggled.connect(toggle)
        items = QListWidget()
        items.addItems([file.name for file in folder.glob("*.py")])
        return panel(box, QLabel(f"Ordner: {folder}"), items)


class AiModule(ForgeModule):
    id, title = "ai", "FORGE AI"

    def create_widget(self, context):
        return QLabel("FORGE AI: noch nicht angebunden (KI-Anbieter muss entschieden werden).")


class SettingsModule(ForgeModule):
    id, title = "settings", "Settings & System"

    def create_widget(self, context):
        level = QComboBox()
        level.addItems(["DEBUG", "INFO", "WARNING", "ERROR"])
        level.setCurrentText(context.config.get("log_level"))

        def change(value):
            context.config.set("log_level", value)
            context.config.save()
            context.logger.setLevel(value)

        level.currentTextChanged.connect(change)
        page = QWidget()
        QFormLayout(page).addRow("Log-Stufe", level)
        return page

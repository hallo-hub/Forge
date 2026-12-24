"""Terminal, Build, Git und Tests auf Basis des gemeinsamen Runners."""
import os

from PySide6.QtWidgets import QInputDialog, QLineEdit

from ..core.module import ForgeModule
from ..ui.runner import Runner, python_exe


class TerminalModule(ForgeModule):
    id, title = "terminal", "Terminal"

    def create_widget(self, context):
        view = Runner(context)
        line = QLineEdit(placeholderText="Befehl eingeben, Enter startet")

        def start():
            command = line.text().strip()
            if command:
                if os.name == "nt":
                    view.run("cmd", ["/c", command])
                else:
                    view.run("sh", ["-c", command])
                line.clear()

        line.returnPressed.connect(start)
        view.layout().addWidget(line)
        return view


class BuildModule(ForgeModule):
    id, title = "build", "Build Engine"

    def create_widget(self, context):
        view = Runner(context)

        def build():
            script, ok = QInputDialog.getText(view, "Build", "Startskript:", text="main.py")
            if ok and script:
                view.run(python_exe(), ["-m", "PyInstaller", "--noconfirm", "--", script])

        view.add_button("EXE bauen (PyInstaller)", build)
        return view


class GitModule(ForgeModule):
    id, title = "git", "Version Control"

    def create_widget(self, context):
        view = Runner(context)

        def commit():
            message, ok = QInputDialog.getText(view, "Commit", "Nachricht (nur vorgemerkte Dateien):")
            if ok and message.strip():
                view.run("git", ["commit", "-m", message])

        for text, args in [("Status", ["status"]), ("Diff", ["diff"]), ("Alles vormerken", ["add", "-A"]),
                           ("Log", ["log", "--oneline", "-20"]), ("Pull", ["pull", "--ff-only"]), ("Push", ["push"])]:
            view.add_button(text, lambda a=args: view.run("git", a))
        view.add_button("Commit", commit)
        return view


class TestModule(ForgeModule):
    id, title = "tests", "Test Center"

    def create_widget(self, context):
        view = Runner(context)
        view.add_button("pytest starten", lambda: view.run(python_exe(), ["-m", "pytest"]))
        return view

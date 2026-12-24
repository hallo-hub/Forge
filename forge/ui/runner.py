"""Gemeinsame Prozessausgabe für Terminal, Build, Git und Tests."""
import shutil
import sys

from PySide6.QtCore import QProcess
from PySide6.QtWidgets import QHBoxLayout, QPlainTextEdit, QPushButton, QVBoxLayout, QWidget


def python_exe():
    if getattr(sys, "frozen", False):
        return shutil.which("python") or "python"
    return sys.executable


class Runner(QWidget):
    def __init__(self, context):
        super().__init__()
        self.context = context
        self.output = QPlainTextEdit(readOnly=True)
        self.output.setMaximumBlockCount(5000)
        self.process = QProcess(self)
        self.process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        self.process.readyReadStandardOutput.connect(self._read)
        self.process.finished.connect(lambda code, _: self.output.appendPlainText(f"[Ende: {code}]"))
        self.process.errorOccurred.connect(
            lambda _: self.output.appendPlainText(f"[Fehler: {self.process.errorString()}]"))
        self.bar = QHBoxLayout()
        self.add_button("Stopp", self.process.kill)
        layout = QVBoxLayout(self)
        layout.addLayout(self.bar)
        layout.addWidget(self.output)

    def add_button(self, text, slot):
        button = QPushButton(text)
        button.clicked.connect(lambda _=False: slot())
        self.bar.addWidget(button)

    def run(self, program, args):
        if self.process.state() != QProcess.ProcessState.NotRunning:
            self.output.appendPlainText("[Es läuft bereits ein Prozess]")
            return
        self.output.appendPlainText("> " + " ".join([program, *args]))
        self.process.setWorkingDirectory(str(self.context.workspace.root))
        self.process.start(program, args)

    def _read(self):
        data = bytes(self.process.readAllStandardOutput())
        self.output.appendPlainText(data.decode("utf-8", errors="replace").rstrip())

    def can_close(self):
        if self.process.state() != QProcess.ProcessState.NotRunning:
            self.process.kill()
            self.process.waitForFinished(2000)
        return True

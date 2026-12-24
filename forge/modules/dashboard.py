from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from .. import __version__
from ..core.module import Context, ForgeModule


class DashboardModule(ForgeModule):
    id = "dashboard"
    title = "Dashboard"

    def create_widget(self, context: Context):
        label = QLabel(f"FORGE {__version__}\nBuild. Create. Develop.")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return label

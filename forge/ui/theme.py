"""Einheitliche Designrichtlinien: dunkles Theme im IDE-Stil."""
STYLE = """
QWidget { background: #1f1f1f; color: #d4d4d4; font-family: "Segoe UI"; font-size: 13px; }
QMenuBar, QMenu { background: #181818; border: none; }
QMenuBar::item:selected, QMenu::item:selected { background: #2a2d2e; }
QStatusBar { background: #68217a; color: white; }
QStatusBar QLabel { background: transparent; color: white; padding: 0 8px; }
QListWidget#nav { background: #181818; border: none; border-right: 1px solid #2b2b2b; outline: 0; }
QListWidget#nav::item { padding: 11px 14px; color: #9d9d9d; border-left: 3px solid transparent; }
QListWidget#nav::item:hover { color: white; background: #222; }
QListWidget#nav::item:selected { color: white; background: #2a2d2e; border-left: 3px solid #a371f7; }
QListWidget, QTreeView, QPlainTextEdit { background: #1f1f1f; border: 1px solid #2b2b2b; outline: 0; }
QPlainTextEdit { font-family: "Cascadia Code", "Consolas", monospace; selection-background-color: #264f78; }
QTreeView::item:selected, QListWidget::item:selected { background: #37373d; color: white; }
QHeaderView::section { background: #181818; border: none; padding: 6px; }
QLineEdit, QComboBox { background: #313131; border: 1px solid #3c3c3c; border-radius: 4px; padding: 6px; }
QLineEdit:focus, QComboBox:focus { border-color: #a371f7; }
QPushButton { background: #313131; border: 1px solid #3c3c3c; border-radius: 4px; padding: 6px 14px; }
QPushButton:hover { background: #3c3c3c; border-color: #a371f7; }
QTabWidget::pane { border: none; }
QTabBar::tab { background: #181818; color: #9d9d9d; padding: 8px 14px; border-top: 2px solid transparent; }
QTabBar::tab:selected { background: #1f1f1f; color: white; border-top: 2px solid #a371f7; }
QScrollBar:vertical { background: transparent; width: 10px; }
QScrollBar::handle:vertical { background: #444; border-radius: 5px; min-height: 30px; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; width: 0; }
"""

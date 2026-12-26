"""Einheitliche Designrichtlinien (dunkles Theme)."""
STYLE = """
QWidget { background: #1e1f24; color: #e4e4e7; font-size: 13px; }
QListWidget, QPlainTextEdit, QTreeView, QLineEdit, QComboBox {
    background: #16171b; border: 1px solid #33353d; border-radius: 4px; }
QListWidget::item { padding: 8px; }
QListWidget::item:selected, QTreeView::item:selected { background: #c2540a; color: white; }
QPushButton { background: #2c2e36; border: 1px solid #44464f; border-radius: 4px; padding: 6px 12px; }
QPushButton:hover { border-color: #f97316; }
"""

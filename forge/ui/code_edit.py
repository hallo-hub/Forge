"""Textfeld mit Zeilennummern."""
from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QPlainTextEdit, QWidget


class _Gutter(QWidget):
    def paintEvent(self, event):
        editor = self.parent()
        painter = QPainter(self)
        painter.fillRect(event.rect(), QColor("#1f1f1f"))
        painter.setPen(QColor("#6e7681"))
        painter.setFont(editor.font())
        block = editor.firstVisibleBlock()
        while block.isValid():
            box = editor.blockBoundingGeometry(block).translated(editor.contentOffset())
            if box.top() > event.rect().bottom():
                break
            painter.drawText(QRect(0, int(box.top()), self.width() - 10, editor.fontMetrics().height()),
                             Qt.AlignmentFlag.AlignRight, str(block.blockNumber() + 1))
            block = block.next()


class CodeEdit(QPlainTextEdit):
    def __init__(self):
        super().__init__()
        self.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
        self.gutter = _Gutter(self)
        self.blockCountChanged.connect(self._margin)
        self.updateRequest.connect(lambda *_: self.gutter.update())
        self._margin()

    def _width(self):
        return 24 + self.fontMetrics().horizontalAdvance("9") * max(3, len(str(self.blockCount())))

    def _margin(self, *_):
        self.setViewportMargins(self._width(), 0, 0, 0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        rect = self.contentsRect()
        self.gutter.setGeometry(rect.left(), rect.top(), self._width(), rect.height())

"""Einfache Python-Syntaxhervorhebung."""
import keyword
import re

from PySide6.QtGui import QColor, QSyntaxHighlighter, QTextCharFormat

TOKEN = re.compile(
    r"(?P<string>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')|(?P<comment>#.*)"
    r"|(?P<keyword>\b(?:" + "|".join(keyword.kwlist) + r")\b)|(?P<number>\b\d+(?:\.\d+)?\b)")
COLORS = {"string": "#86efac", "comment": "#71717a", "keyword": "#fb923c", "number": "#7dd3fc"}


class PythonHighlighter(QSyntaxHighlighter):
    enabled = False

    def highlightBlock(self, text):
        if not self.enabled:
            return
        for match in TOKEN.finditer(text):
            style = QTextCharFormat()
            style.setForeground(QColor(COLORS[match.lastgroup]))
            # Qt zählt in UTF-16-Einheiten
            start = len(text[:match.start()].encode("utf-16-le")) // 2
            length = len(match.group().encode("utf-16-le")) // 2
            self.setFormat(start, length, style)

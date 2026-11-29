from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QPushButton, QWidget


class ColorSwatchButton(QPushButton):
    """A large, number-free, clickable palette square."""

    def __init__(self, index: int, color: str, legal: bool, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.index = index
        self.color = QColor(color)
        self.legal = legal
        self.setText("")
        self.setCheckable(True)
        self.setEnabled(legal)
        self.setAccessibleName(
            f"Boja {index + 1}" + (" · dozvoljena" if legal else " · nije dozvoljena")
        )
        self.setToolTip(f"Boja {index + 1}")
        cursor = Qt.CursorShape.PointingHandCursor if legal else Qt.CursorShape.ForbiddenCursor
        self.setCursor(cursor)
        self.setFixedSize(40, 40)

    def paintEvent(self, _event) -> None:  # noqa: N802 - Qt event naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        bounds = self.rect().adjusted(2, 2, -2, -2)

        border = QColor("#233752") if self.isChecked() else QColor("#FFFFFF")
        painter.setPen(QPen(border, 3 if self.isChecked() else 2))
        painter.setBrush(self.color)
        painter.drawRoundedRect(bounds, 7, 7)

        if not self.legal:
            painter.setPen(QPen(QColor(45, 54, 68, 145), 2.4))
            inset = max(8, self.width() // 4)
            painter.drawLine(inset, inset, self.width() - inset, self.height() - inset)
            painter.drawLine(self.width() - inset, inset, inset, self.height() - inset)

        if self.hasFocus() and self.legal:
            focus = self.rect().adjusted(0, 0, -1, -1)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor("#577DC3"), 1.5))
            painter.drawRoundedRect(focus, 9, 9)

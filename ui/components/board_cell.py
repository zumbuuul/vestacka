from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import QWidget

from game import Cell, Owner


class BoardCell(QWidget):
    """One colored board square with a visible owner marker."""

    def __init__(
        self,
        cell: Cell,
        color: str,
        pixel_size: int,
        start_label: str = "",
        row: int = 0,
        col: int = 0,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.cell = cell
        self.color = QColor(color)
        self.start_label = start_label
        self.setFixedSize(pixel_size, pixel_size)
        owner_name = {
            Owner.NEUTRAL: "neutralno polje",
            Owner.P1: "polje igrača P1",
            Owner.P2: "polje igrača P2",
        }[cell.owner]
        self.setAccessibleName(f"Red {row + 1}, kolona {col + 1}, {owner_name}")
        self.setToolTip(f"Red {row + 1}, kolona {col + 1} · {owner_name}")

    def paintEvent(self, _event) -> None:  # noqa: N802 - Qt event naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        square = self.rect().adjusted(1, 1, -1, -1)
        painter.setPen(QPen(QColor("#FFFFFF"), 1.5))
        painter.setBrush(self.color)
        painter.drawRoundedRect(square, 4, 4)

        if self.cell.owner is Owner.NEUTRAL:
            return

        if self.start_label and self.width() >= 32:
            diameter = min(self.width() - 8, 34)
            center = self.rect().center()
            x = center.x() - diameter // 2
            y = center.y() - diameter // 2
            if self.cell.owner is Owner.P1:
                fill, text_color, outline = (
                    QColor("#202631"),
                    QColor("#FFFFFF"),
                    QColor("#FFFFFF"),
                )
            else:
                fill, text_color, outline = (
                    QColor("#FFFFFF"),
                    QColor("#202631"),
                    QColor("#687386"),
                )
            painter.setPen(QPen(outline, 1.3))
            painter.setBrush(fill)
            painter.drawEllipse(x, y, diameter, diameter)
            font = QFont(self.font())
            font.setBold(True)
            font.setPixelSize(max(8, int(diameter * 0.35)))
            painter.setFont(font)
            painter.setPen(text_color)
            painter.drawText(x, y, diameter, diameter, Qt.AlignmentFlag.AlignCenter, self.start_label)
            return

        diameter = max(5, int(self.width() * 0.28))
        center = self.rect().center()
        x = center.x() - diameter // 2
        y = center.y() - diameter // 2
        fill = QColor("#171B22") if self.cell.owner is Owner.P1 else QColor("#FFFFFF")
        outline = QColor("#FFFFFF") if self.cell.owner is Owner.P1 else QColor("#303846")
        painter.setPen(QPen(outline, 1.1))
        painter.setBrush(fill)
        painter.drawEllipse(x, y, diameter, diameter)

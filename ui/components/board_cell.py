from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget

from domain.models import Cell, Owner


class BoardCell(QWidget):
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
        self.setFixedSize(pixel_size, pixel_size)
        owner_name = {
            Owner.NEUTRAL: "neutralno polje",
            Owner.P1: "polje igrača P1",
            Owner.P2: "polje igrača P2",
        }[cell.owner]
        self.setAccessibleName(f"Red {row + 1}, kolona {col + 1}, {owner_name}")
        self.setToolTip(f"Red {row + 1}, kolona {col + 1} · {owner_name}")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.tile = QFrame()
        self.tile.setStyleSheet(
            f"background-color: {color}; border: 1px solid #FFFFFF; border-radius: 4px;"
        )
        tile_layout = QVBoxLayout(self.tile)
        tile_layout.setContentsMargins(0, 0, 0, 0)
        tile_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if cell.owner is not Owner.NEUTRAL:
            if start_label and pixel_size >= 32:
                marker_size = min(pixel_size - 8, 34)
                marker = QLabel(start_label)
                marker.setFixedSize(marker_size, marker_size)
                if cell.owner is Owner.P1:
                    marker.setStyleSheet(
                        "background-color: #202631; color: #FFFFFF; border: 1px solid #FFFFFF; "
                        f"border-radius: {marker_size // 2}px; font-weight: 700;"
                    )
                else:
                    marker.setStyleSheet(
                        "background-color: #FFFFFF; color: #202631; border: 1px solid #687386; "
                        f"border-radius: {marker_size // 2}px; font-weight: 700;"
                    )
                marker.setAlignment(Qt.AlignmentFlag.AlignCenter)
                tile_layout.addWidget(marker, 0, Qt.AlignmentFlag.AlignCenter)
            else:
                marker_size = max(5, int(pixel_size * 0.28))
                marker = QFrame()
                marker.setFixedSize(marker_size, marker_size)
                if cell.owner is Owner.P1:
                    marker.setStyleSheet(
                        "background-color: #171B22; border: 1px solid #FFFFFF; "
                        f"border-radius: {marker_size // 2}px;"
                    )
                else:
                    marker.setStyleSheet(
                        "background-color: #FFFFFF; border: 1px solid #303846; "
                        f"border-radius: {marker_size // 2}px;"
                    )
                tile_layout.addWidget(marker, 0, Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(self.tile)

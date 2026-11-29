from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton, QWidget


class ColorSwatchButton(QPushButton):
    def __init__(
        self,
        color_index: int,
        color: str,
        legal: bool,
        pixel_size: int,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.color_index = color_index
        self.legal = legal
        self.setText("" if legal else "×")
        self.setCheckable(True)
        self.setEnabled(legal)
        self.setAccessibleName(
            f"Boja {color_index + 1}" + (" · dozvoljena" if legal else " · nije dozvoljena")
        )
        self.setToolTip(f"Boja {color_index + 1}")
        cursor = Qt.CursorShape.PointingHandCursor if legal else Qt.CursorShape.ForbiddenCursor
        self.setCursor(cursor)
        self.setFixedSize(pixel_size, pixel_size)
        self.setStyleSheet(
            f"""
            QPushButton {{
                background-color: {color};
                color: #303846;
                border: 2px solid #FFFFFF;
                border-radius: 8px;
                padding: 0px;
                font-size: 19px;
                font-weight: 700;
            }}
            QPushButton:checked {{
                border: 3px solid #233752;
            }}
            QPushButton:focus {{
                border: 3px solid #577DC3;
            }}
            QPushButton:disabled {{
                background-color: {color};
                color: #303846;
            }}
            """
        )

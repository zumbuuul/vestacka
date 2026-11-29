from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QWidget

from ui.components.color_swatch_button import ColorSwatchButton


class ColorPalette(QWidget):
    color_selected = Signal(int)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._buttons: list[ColorSwatchButton] = []
        self._selected_index: int | None = None
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(5)
        self.setMinimumHeight(46)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)

    @property
    def selected_index(self) -> int | None:
        return self._selected_index

    def set_palette(self, colors: tuple[str, ...], legal_colors: list[int]) -> None:
        self._clear()
        self._selected_index = None
        self._buttons = []
        allowed = set(legal_colors)
        pixel_size = self._button_size(len(colors))
        for index, color in enumerate(colors):
            button = ColorSwatchButton(index, color, index in allowed, pixel_size, self)
            button.clicked.connect(lambda _checked=False, choice=index: self._select(choice))
            self._buttons.append(button)
            self._layout.addWidget(button)

    def _select(self, index: int) -> None:
        self._selected_index = index
        for button in self._buttons:
            button.setChecked(button.index == index)
        self.color_selected.emit(index)

    def clear_selection(self) -> None:
        self._selected_index = None
        for button in self._buttons:
            button.setChecked(False)

    def _clear(self) -> None:
        while self._layout.count():
            item = self._layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    @staticmethod
    def _button_size(count: int) -> int:
        if count <= 8:
            return 46
        if count <= 11:
            return 42
        if count <= 13:
            return 38
        return 34

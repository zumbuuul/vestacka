from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QWidget

from ui.components.color_swatch_button import ColorSwatchButton


class ColorPalette(QWidget):
    """Single-row palette that emits the selected legal color index."""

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
        for index, color in enumerate(colors):
            button = ColorSwatchButton(index, color, index in allowed, self)
            button.clicked.connect(lambda _checked=False, choice=index: self._select(choice))
            self._buttons.append(button)
            self._layout.addWidget(button)
        self._resize_swatches()

    def _select(self, index: int) -> None:
        self._selected_index = index
        for button in self._buttons:
            button.setChecked(button.index == index)
        self.color_selected.emit(index)

    def _clear(self) -> None:
        while self._layout.count():
            item = self._layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt event naming
        super().resizeEvent(event)
        self._resize_swatches()

    def _resize_swatches(self) -> None:
        count = len(self._buttons)
        if not count:
            return
        available = max(0, self.width())
        spacing = 6
        if count > 1:
            spacing = max(2, min(spacing, (available - 28 * count) // (count - 1)))
        button_size = max(24, min(48, (available - spacing * (count - 1)) // count))
        self._layout.setSpacing(spacing)
        for button in self._buttons:
            button.setFixedSize(button_size, button_size)

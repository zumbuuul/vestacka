from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QScrollArea, QSizePolicy, QWidget

from game import GameState, Owner
from ui.components.board_cell import BoardCell


class BoardView(QScrollArea):
    """Scrollable grid composed from reusable ``BoardCell`` widgets."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("BoardScroll")
        self.setWidgetResizable(False)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setMinimumHeight(380)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

    def set_state(self, state: GameState) -> None:
        spacing = 3
        cell_size = max(18, min(42, 630 // state.size))
        board = QWidget()
        board.setObjectName("BoardWidget")
        grid = QGridLayout(board)
        grid.setContentsMargins(2, 2, 2, 2)
        grid.setSpacing(spacing)

        for row_index, row in enumerate(state.board):
            for col_index, cell in enumerate(row):
                marker = ""
                if row_index == 0 and col_index == 0 and cell.owner is Owner.P1:
                    marker = "P1"
                elif (
                    row_index == state.size - 1
                    and col_index == state.size - 1
                    and cell.owner is Owner.P2
                ):
                    marker = "P2"
                grid.addWidget(
                    BoardCell(
                        cell=cell,
                        color=state.palette[cell.color],
                        pixel_size=cell_size,
                        start_label=marker,
                        row=row_index,
                        col=col_index,
                    ),
                    row_index,
                    col_index,
                )

        total_size = state.size * cell_size + (state.size - 1) * spacing + 4
        board.setFixedSize(total_size, total_size)
        self.setWidget(board)

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from game import GameState, get_legal_moves
from ui.components.board_view import BoardView
from ui.components.card import Card
from ui.components.color_palette import ColorPalette
from ui.components.game_summary import GameSummary


class GamePage(QWidget):
    """Compose the game summary, board, and selectable palette."""

    new_game_requested = Signal()

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("Page")
        self.state: GameState | None = None
        self.selected_color_index: int | None = None

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(26, 20, 26, 24)
        page_layout.setSpacing(16)

        heading = QHBoxLayout()
        self.title = QLabel("Stanje igre")
        self.title.setObjectName("PageTitle")
        heading.addWidget(self.title)
        heading.addStretch(1)

        self.new_game_button = QPushButton("Nova igra")
        self.new_game_button.setObjectName("SecondaryButton")
        self.new_game_button.clicked.connect(lambda: self.new_game_requested.emit())
        heading.addWidget(self.new_game_button)
        page_layout.addLayout(heading)

        body = QHBoxLayout()
        body.setSpacing(16)
        page_layout.addLayout(body, 1)

        summary_card = Card("Partija")
        summary_card.setFixedWidth(250)
        self.summary = GameSummary()
        summary_card.content_layout.addWidget(self.summary, 1)
        body.addWidget(summary_card)

        board_card = Card()
        body.addWidget(board_card, 1)

        board_heading = QHBoxLayout()
        board_title = QLabel("Tabla")
        board_title.setObjectName("SectionTitle")
        self.board_dimensions = QLabel()
        self.board_dimensions.setObjectName("MutedLabel")
        board_heading.addWidget(board_title)
        board_heading.addStretch(1)
        board_heading.addWidget(self.board_dimensions)
        board_card.content_layout.addLayout(board_heading)

        self.board_view = BoardView()
        board_card.content_layout.addWidget(self.board_view, 1)

        palette_heading = QHBoxLayout()
        self.palette_title = QLabel("Paleta")
        self.palette_title.setObjectName("SectionTitle")
        palette_heading.addWidget(self.palette_title)
        palette_heading.addStretch(1)
        board_card.content_layout.addLayout(palette_heading)

        self.palette = ColorPalette()
        self.palette.color_selected.connect(self._on_color_selected)
        board_card.content_layout.addWidget(self.palette)

    def set_state(self, state: GameState) -> None:
        self.state = state
        self.board_dimensions.setText(f"{state.size} × {state.size} · {state.color_count}")
        self.summary.set_state(state)
        self.board_view.set_state(state)
        legal_colors = get_legal_moves(state, state.current_player)
        self.palette.set_palette(state.palette, legal_colors)
        self.selected_color_index = None

    def _on_color_selected(self, index: int) -> None:
        self.selected_color_index = index

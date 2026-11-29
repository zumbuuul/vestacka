from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget

from game import GameMode, GameState, Owner, check_game_over, region_sizes
from ui.components.player_row import PlayerRow


class GameSummary(QWidget):
    """Reusable current-player, score, and result summary."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        self.current_label = QLabel()
        self.current_label.setObjectName("ActivePlayer")
        self.current_label.setWordWrap(True)
        layout.addWidget(self.current_label)

        self.mode_label = QLabel()
        self.mode_label.setObjectName("ModeLabel")
        layout.addWidget(self.mode_label)

        layout.addWidget(self._divider())

        region_title = QLabel("Regioni")
        region_title.setObjectName("SectionTitle")
        layout.addWidget(region_title)

        self.p1_row = PlayerRow(Owner.P1)
        self.p2_row = PlayerRow(Owner.P2)
        layout.addWidget(self.p1_row)
        layout.addWidget(self.p2_row)

        layout.addWidget(self._divider())

        self.neutral_count = QLabel()
        self.neutral_count.setObjectName("StatLabel")
        layout.addWidget(self.neutral_count)

        self.result_label = QLabel()
        self.result_label.setObjectName("ResultBanner")
        self.result_label.setWordWrap(True)
        self.result_label.hide()
        layout.addWidget(self.result_label)
        layout.addStretch(1)

    def set_state(self, state: GameState) -> None:
        sizes = region_sizes(state)
        neutral = state.size * state.size - sizes[Owner.P1] - sizes[Owner.P2]
        controller = state.controller_by_player[state.current_player]
        color = "Crni" if state.current_player is Owner.P1 else "Beli"
        self.current_label.setText(f"Na potezu: {color} · {controller}")
        self.mode_label.setText("PvP" if state.mode is GameMode.PLAYER_VS_PLAYER else "PvC")
        self.p1_row.set_controller(state.controller_by_player[Owner.P1])
        self.p2_row.set_controller(state.controller_by_player[Owner.P2])
        self.p1_row.set_count(sizes[Owner.P1])
        self.p2_row.set_count(sizes[Owner.P2])
        self.neutral_count.setText(f"Neutralna: {neutral}")

        result = check_game_over(state)
        if result is None:
            self.result_label.hide()
        elif result.draw:
            self.result_label.setText("Nerešeno")
            self.result_label.show()
        else:
            winner_color = "Crni" if result.winner is Owner.P1 else "Beli"
            self.result_label.setText(f"Pobednik: {winner_color}")
            self.result_label.show()

    @staticmethod
    def _divider() -> QFrame:
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setObjectName("Divider")
        return divider

from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QWidget

from game import Owner


class PlayerRow(QWidget):
    """Reusable player identity and region-size row."""

    def __init__(self, player: Owner, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.player = player
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        self.marker = QFrame()
        self.marker.setFixedSize(12, 12)
        self.marker.setObjectName("BlackMarker" if player is Owner.P1 else "WhiteMarker")
        self.name = QLabel("P1" if player is Owner.P1 else "P2")
        self.name.setObjectName("StatLabel")
        self.count = QLabel("0")
        self.count.setObjectName("StatValue")
        layout.addWidget(self.marker)
        layout.addWidget(self.name, 1)
        layout.addWidget(self.count)

    def set_count(self, count: int) -> None:
        self.count.setText(str(count))

    def set_controller(self, controller: str) -> None:
        player_name = "P1" if self.player is Owner.P1 else "P2"
        self.name.setText(f"{player_name} · {controller}")

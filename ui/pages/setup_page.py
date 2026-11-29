from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
    QFormLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from domain.models import GameConfig, GameMode, Owner
from ui.components.card import Card


class SetupPage(QWidget):

    start_requested = Signal(object)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("Page")

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(32, 28, 32, 32)
        page_layout.addWidget(self._title())
        page_layout.addStretch(1)

        card = Card("Nova igra")
        card.setMaximumWidth(560)
        card.setMinimumWidth(470)
        card_layout = card.content_layout

        form = QFormLayout()
        form.setHorizontalSpacing(22)
        form.setVerticalSpacing(16)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        self.mode_combo = QComboBox()
        self.mode_combo.addItem("Igrač protiv igrača", GameMode.PLAYER_VS_PLAYER)
        self.mode_combo.addItem("Igrač protiv računara", GameMode.PLAYER_VS_COMPUTER)
        form.addRow("Režim", self.mode_combo)

        self.first_player_combo = QComboBox()
        self.first_player_combo.addItem("Crni", "p1")
        self.first_player_combo.addItem("Beli", "p2")
        form.addRow("Ko prvi igra", self.first_player_combo)

        self.size_spin = QSpinBox()
        self.size_spin.setRange(2, 30)
        self.size_spin.setValue(10)
        form.addRow("Dimenzija table N", self.size_spin)

        self.color_count_spin = QSpinBox()
        self.color_count_spin.setRange(2, 15)
        self.color_count_spin.setValue(8)
        form.addRow("Broj boja K", self.color_count_spin)

        card_layout.addLayout(form)

        self.start_button = QPushButton("Započni igru")
        self.start_button.setObjectName("PrimaryButton")
        self.start_button.setMinimumHeight(46)
        self.start_button.clicked.connect(lambda: self._start_game())
        card_layout.addWidget(self.start_button)

        page_layout.addWidget(card, 0, Qt.AlignmentFlag.AlignHCenter)
        page_layout.addStretch(2)

    @staticmethod
    def _title():
        title = QLabel("Borba za teritoriju")
        title.setObjectName("PageTitle")
        return title

    def _start_game(self) -> None:
        first_player = (
            Owner.P1 if self.first_player_combo.currentData() == "p1" else Owner.P2
        )
        self.start_requested.emit(
            GameConfig(
                size=self.size_spin.value(),
                color_count=self.color_count_spin.value(),
                mode=self.mode_combo.currentData(),
                first_player=first_player,
            )
        )

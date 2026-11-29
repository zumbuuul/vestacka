from PySide6.QtWidgets import QMainWindow, QStackedWidget

from game import GameMode, create_initial_state
from ui.pages.game_page import GamePage
from ui.pages.setup_page import SetupPage


class MainWindow(QMainWindow):
    """Own page navigation and connect setup input to initial state creation."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Borba za teritoriju")
        self.resize(1220, 860)
        self.setMinimumSize(980, 700)

        self.pages = QStackedWidget()
        self.setup_page = SetupPage()
        self.game_page = GamePage()
        self.pages.addWidget(self.setup_page)
        self.pages.addWidget(self.game_page)
        self.setCentralWidget(self.pages)

        self.setup_page.start_requested.connect(self._start_game)
        self.game_page.new_game_requested.connect(self._show_setup)

    def _start_game(self, config: dict) -> None:
        state = create_initial_state(
            size=config["size"],
            color_count=config["color_count"],
            mode=config["mode"],
            first_choice=config["first_choice"],
        )
        self.game_page.set_state(state)
        self.pages.setCurrentWidget(self.game_page)

    def _show_setup(self) -> None:
        self.pages.setCurrentWidget(self.setup_page)

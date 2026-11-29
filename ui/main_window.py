from PySide6.QtWidgets import QMainWindow, QStackedWidget

from domain.models import GameConfig
from Controllers.game_end_checker import GameEndChecker
from Controllers.initial_state_factory import InitialStateFactory
from Controllers.move_generator import MoveGenerator
from Controllers.move_validator import MoveValidator
from ui.pages.game_page import GamePage
from ui.pages.setup_page import SetupPage


class MainWindow(QMainWindow):

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Borba za teritoriju")
        self.resize(1220, 860)
        self.setMinimumSize(980, 700)

        move_generator = MoveGenerator()
        self._state_factory = InitialStateFactory()

        self.pages = QStackedWidget()
        self.setup_page = SetupPage()
        self.game_page = GamePage(
            move_generator=move_generator,
            move_validator=MoveValidator(move_generator),
            game_end_checker=GameEndChecker(move_generator),
        )
        self.pages.addWidget(self.setup_page)
        self.pages.addWidget(self.game_page)
        self.setCentralWidget(self.pages)

        self.setup_page.start_requested.connect(self._start_game)
        self.game_page.new_game_requested.connect(self._show_setup)

    def _start_game(self, config: GameConfig) -> None:
        state = self._state_factory.create(config)
        self.game_page.set_state(state)
        self.pages.setCurrentWidget(self.game_page)

    def _show_setup(self) -> None:
        self.pages.setCurrentWidget(self.setup_page)

import random

from domain.models import (
    DEFAULT_PALETTE,
    Cell,
    Controller,
    GameConfig,
    GameMode,
    GameState,
    Owner,
)
from Controllers.rules import orthogonal_neighbors


class InitialStateFactory:
    def __init__(
        self,
        random_source: random.Random | None = None,
        palette: tuple[str, ...] = DEFAULT_PALETTE,
    ) -> None:
        self._random = random_source if random_source is not None else random.Random()
        self._palette = palette

    def create(self, config: GameConfig) -> GameState:
        palette = self._palette[: config.color_count]
        if len(palette) != config.color_count:
            raise ValueError("Paleta nema dovoljno boja za izabrani K.")
        board = []
        for _ in range(config.size):
            row = []
            for _ in range(config.size):
                color_index = self._random.randrange(config.color_count)
                row.append(Cell(color_index))
            board.append(row)
        last = config.size - 1
        start_positions = {
            Owner.P1: (0, 0),
            Owner.P2: (last, last),
        }
        for player, (row, col) in start_positions.items():
            board[row][col] = Cell(board[row][col].color, player)
        self._claim_starting_regions(board, start_positions)

        if config.mode is GameMode.PLAYER_VS_PLAYER:
            p1_controller = Controller.HUMAN
            p2_controller = Controller.HUMAN
        else:
            p1_controller = Controller.HUMAN
            p2_controller = Controller.COMPUTER

        return GameState(
            board=tuple(tuple(row) for row in board),
            palette=palette,
            current_player=config.first_player,
            mode=config.mode,
            p1_controller=p1_controller,
            p2_controller=p2_controller,
        )

    def _claim_starting_regions(
        self,
        board: list[list[Cell]],
        start_positions: dict[Owner, tuple[int, int]],
    ) -> None:
        region_colors = {
            player: board[row][col].color
            for player, (row, col) in start_positions.items()
        }
        frontiers = {
            player: [position]
            for player, position in start_positions.items()
        }
        board_size = len(board)

        while frontiers[Owner.P1] or frontiers[Owner.P2]:
            claims: dict[tuple[int, int], set[Owner]] = {}
            for player, positions in frontiers.items():
                for row, col in positions:
                    for next_row, next_col in orthogonal_neighbors(row, col, board_size):
                        cell = board[next_row][next_col]
                        if cell.owner is Owner.NEUTRAL and cell.color == region_colors[player]:
                            position = (next_row, next_col)
                            claims.setdefault(position, set()).add(player)

            next_frontiers = {Owner.P1: [], Owner.P2: []}
            for (row, col), players in claims.items():
                owner = self._random.choice(sorted(players))
                cell = board[row][col]
                board[row][col] = Cell(cell.color, owner)
                next_frontiers[owner].append((row, col))

            frontiers = next_frontiers

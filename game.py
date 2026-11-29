"""Data and rule helpers required for Phase I of Territory Duel."""

from __future__ import annotations

import random
from dataclasses import dataclass
from enum import Enum, IntEnum


class Owner(IntEnum):
    NEUTRAL = 0
    P1 = 1
    P2 = 2


class GameMode(Enum):
    PLAYER_VS_PLAYER = "pvp"
    PLAYER_VS_COMPUTER = "pvc"


PALETTE: tuple[str, ...] = (
    "#E96F50",  # coral
    "#F4CA58",  # yellow
    "#A7D36A",  # green
    "#9671C4",  # violet
    "#F3A14A",  # orange
    "#46B8C5",  # turquoise
    "#4F79C8",  # blue
    "#D96EA8",  # pink
    "#96715C",  # brown
    "#498C72",  # forest green
    "#8D9ED0",  # periwinkle
    "#E98B8B",  # salmon
    "#78AAB0",  # blue gray
    "#B39A68",  # sand
    "#8A8F9B",  # slate
)


@dataclass(frozen=True, slots=True)
class Cell:
    """One board square: palette index and owner."""

    color: int
    owner: Owner = Owner.NEUTRAL


@dataclass(slots=True)
class GameState:
    """A complete board snapshot and the player/controller setup."""

    board: list[list[Cell]]
    palette: tuple[str, ...]
    current_player: Owner
    mode: GameMode
    controller_by_player: dict[Owner, str]

    @property
    def size(self) -> int:
        return len(self.board)

    @property
    def color_count(self) -> int:
        return len(self.palette)


@dataclass(frozen=True, slots=True)
class GameResult:
    winner: Owner | None
    draw: bool
    reason: str


def create_initial_state(
    size: int,
    color_count: int,
    mode: GameMode,
    first_choice: str,
    rng: random.Random | None = None,
) -> GameState:
    """Create a random board and assign the two starting corner squares."""

    if not 2 <= size <= 30:
        raise ValueError("Dimenzija table mora biti između 2 i 30.")
    if not 2 <= color_count <= 15:
        raise ValueError("Broj boja mora biti između 2 i 15.")

    rng = rng or random.Random()
    palette = PALETTE[:color_count]
    board = [
        [Cell(color=rng.randrange(color_count)) for _ in range(size)]
        for _ in range(size)
    ]

    board[0][0] = Cell(board[0][0].color, Owner.P1)
    board[size - 1][size - 1] = Cell(board[size - 1][size - 1].color, Owner.P2)

    if first_choice not in {"p1", "p2"}:
        raise ValueError("Izaberi crnog ili belog igrača koji prvi igra.")

    current_player = Owner.P1 if first_choice == "p1" else Owner.P2
    if mode is GameMode.PLAYER_VS_PLAYER:
        controllers = {Owner.P1: "Čovek", Owner.P2: "Čovek"}
    else:
        controllers = {Owner.P1: "Čovek", Owner.P2: "Računar"}

    return GameState(
        board=board,
        palette=palette,
        current_player=current_player,
        mode=mode,
        controller_by_player=controllers,
    )


def region_sizes(state: GameState) -> dict[Owner, int]:
    """Return the number of squares owned by P1 and P2."""

    sizes = {Owner.P1: 0, Owner.P2: 0}
    for row in state.board:
        for cell in row:
            if cell.owner in sizes:
                sizes[cell.owner] += 1
    return sizes


def get_legal_moves(state: GameState, player: Owner) -> list[int]:
    """Return palette indices that expand ``player``'s region or capture P2/P1."""

    if player not in {Owner.P1, Owner.P2}:
        return []

    size = state.size
    opponent = Owner.P2 if player is Owner.P1 else Owner.P1
    legal_colors: set[int] = set()
    player_cells: list[tuple[int, int]] = []
    opponent_cells: list[tuple[int, int]] = []

    for row in range(size):
        for col in range(size):
            owner = state.board[row][col].owner
            if owner is player:
                player_cells.append((row, col))
            elif owner is opponent:
                opponent_cells.append((row, col))

    if not player_cells:
        return []

    touches_opponent = False
    for row, col in player_cells:
        for next_row, next_col in _neighbors(row, col, size):
            neighbor = state.board[next_row][next_col]
            if neighbor.owner is Owner.NEUTRAL:
                # Any adjacent neutral square of this color guarantees growth.
                legal_colors.add(neighbor.color)
            elif neighbor.owner is opponent:
                touches_opponent = True

    if touches_opponent and opponent_cells:
        # A player's region has one current color after each completed move.
        opponent_region_color = state.board[opponent_cells[0][0]][opponent_cells[0][1]].color
        legal_colors.add(opponent_region_color)

    return sorted(legal_colors)


def check_game_over(state: GameState) -> GameResult | None:
    """Return the result when the game ends, otherwise ``None``."""

    sizes = region_sizes(state)
    if sizes[Owner.P1] == 0:
        return GameResult(Owner.P2, False, "P2 je preuzeo sva polja P1.")
    if sizes[Owner.P2] == 0:
        return GameResult(Owner.P1, False, "P1 je preuzeo sva polja P2.")

    if get_legal_moves(state, state.current_player):
        return None

    if sizes[Owner.P1] > sizes[Owner.P2]:
        return GameResult(Owner.P1, False, "P1 ima veći region.")
    if sizes[Owner.P2] > sizes[Owner.P1]:
        return GameResult(Owner.P2, False, "P2 ima veći region.")
    return GameResult(None, True, "Regioni su jednake veličine.")


def _neighbors(row: int, col: int, size: int):
    if row > 0:
        yield row - 1, col
    if row + 1 < size:
        yield row + 1, col
    if col > 0:
        yield row, col - 1
    if col + 1 < size:
        yield row, col + 1

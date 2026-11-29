from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, IntEnum


class Owner(IntEnum):
    NEUTRAL = 0
    P1 = 1
    P2 = 2


class GameMode(Enum):
    PLAYER_VS_PLAYER = "pvp"
    PLAYER_VS_COMPUTER = "pvc"


class Controller(Enum):
    HUMAN = "human"
    COMPUTER = "computer"

    @property
    def label(self) -> str:
        return "Čovek" if self is Controller.HUMAN else "Računar"


DEFAULT_PALETTE: tuple[str, ...] = (
    "#E96F50",
    "#F4CA58",
    "#A7D36A",
    "#9671C4",
    "#F3A14A",
    "#46B8C5",
    "#4F79C8",
    "#D96EA8",
    "#96715C",
    "#498C72",
    "#8D9ED0",
    "#E98B8B",
    "#78AAB0",
    "#B39A68",
    "#8A8F9B",
)


@dataclass(frozen=True, slots=True)
class Cell:
    color: int
    owner: Owner = Owner.NEUTRAL


@dataclass(frozen=True, slots=True)
class Move:
    color_index: int


@dataclass(frozen=True, slots=True)
class GameConfig:
    size: int
    color_count: int
    mode: GameMode
    first_player: Owner

    def __post_init__(self) -> None:
        if not 2 <= self.size <= 30:
            raise ValueError("Dimenzija table mora biti između 2 i 30.")
        if not 2 <= self.color_count <= 15:
            raise ValueError("Broj boja mora biti između 2 i 15.")
        if not isinstance(self.first_player, Owner) or self.first_player not in {
            Owner.P1,
            Owner.P2,
        }:
            raise ValueError("Prvi igrač mora biti P1 ili P2.")
        if not isinstance(self.mode, GameMode):
            raise ValueError("Režim igre nije podržan.")


@dataclass(frozen=True, slots=True)
class GameState:
    board: tuple[tuple[Cell, ...], ...]
    palette: tuple[str, ...]
    current_player: Owner
    mode: GameMode
    p1_controller: Controller
    p2_controller: Controller

    def __post_init__(self) -> None:
        size = len(self.board)
        if not 2 <= size <= 30 or any(len(row) != size for row in self.board):
            raise ValueError("Stanje mora sadržati kvadratnu tablu dimenzije 2–30.")
        if not 2 <= len(self.palette) <= 15:
            raise ValueError("Paleta mora sadržati između 2 i 15 boja.")
        if not isinstance(self.current_player, Owner) or self.current_player not in {
            Owner.P1,
            Owner.P2,
        }:
            raise ValueError("Na potezu mora biti P1 ili P2.")
        if not isinstance(self.mode, GameMode):
            raise ValueError("Stanje sadrži nepodržan režim igre.")
        if not isinstance(self.p1_controller, Controller) or not isinstance(
            self.p2_controller, Controller
        ):
            raise ValueError("Igrač mora imati važeći tip kontrolera.")
        for row in self.board:
            for cell in row:
                if not isinstance(cell.owner, Owner):
                    raise ValueError("Polje sadrži nepoznatog vlasnika.")
                if not 0 <= cell.color < len(self.palette):
                    raise ValueError("Polje sadrži indeks boje van palete.")
        for player in (Owner.P1, Owner.P2):
            region_colors = {
                cell.color
                for row in self.board
                for cell in row
                if cell.owner is player
            }
            if len(region_colors) > 1:
                raise ValueError("Sva polja jednog regiona moraju imati istu boju.")

    @property
    def size(self) -> int:
        return len(self.board)

    @property
    def color_count(self) -> int:
        return len(self.palette)

    def controller_for(self, player: Owner) -> Controller:
        if player is Owner.P1:
            return self.p1_controller
        if player is Owner.P2:
            return self.p2_controller
        raise ValueError("Neutralno polje nema kontrolera.")

    def owned_count(self, player: Owner) -> int:
        return sum(cell.owner is player for row in self.board for cell in row)

    @property
    def neutral_count(self) -> int:
        return sum(
            cell.owner is Owner.NEUTRAL
            for row in self.board
            for cell in row
        )


@dataclass(frozen=True, slots=True)
class GameResult:
    winner: Owner | None
    draw: bool
    reason: str


@dataclass(frozen=True, slots=True)
class MoveValidationResult:
    is_valid: bool
    message: str = ""

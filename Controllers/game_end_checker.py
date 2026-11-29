from domain.models import GameResult, GameState, Owner
from Controllers.move_generator import MoveGenerator


class GameEndChecker:
    def __init__(self, move_generator: MoveGenerator) -> None:
        self._move_generator = move_generator

    def check(self, state: GameState) -> GameResult | None:
        p1_count = state.owned_count(Owner.P1)
        p2_count = state.owned_count(Owner.P2)

        if p1_count == 0:
            return GameResult(Owner.P2, False, "P2 je preuzeo sva polja P1.")
        if p2_count == 0:
            return GameResult(Owner.P1, False, "P1 je preuzeo sva polja P2.")

        if self._move_generator.get_legal_moves(state, state.current_player):
            return None

        if p1_count > p2_count:
            return GameResult(Owner.P1, False, "P1 ima veći region.")
        if p2_count > p1_count:
            return GameResult(Owner.P2, False, "P2 ima veći region.")
        return GameResult(None, True, "Regioni su jednake veličine.")

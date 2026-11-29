from domain.models import GameState, Move, MoveValidationResult, Owner
from Controllers.move_generator import MoveGenerator


class MoveValidator:
    def __init__(self, move_generator: MoveGenerator) -> None:
        self._move_generator = move_generator

    def validate(
        self,
        state: GameState,
        player: Owner,
        move: Move,
    ) -> MoveValidationResult:
        if player not in {Owner.P1, Owner.P2}:
            return MoveValidationResult(False, "Izaberi P1 ili P2.")
        if player is not state.current_player:
            return MoveValidationResult(False, "Potez nije na redu za ovog igrača.")
        if not 0 <= move.color_index < state.color_count:
            return MoveValidationResult(False, "Izabrana boja ne postoji u paleti.")
        if move not in self._move_generator.get_legal_moves(state, player):
            return MoveValidationResult(False, "Izabrana boja nije dozvoljena.")
        return MoveValidationResult(True)

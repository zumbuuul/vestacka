from domain.models import GameState, Move, Owner
from Controllers.rules import orthogonal_neighbors


class MoveGenerator:
    def get_legal_moves(self, state: GameState, player: Owner) -> tuple[Move, ...]:
        if player not in {Owner.P1, Owner.P2}:
            return ()

        opponent = Owner.P2 if player is Owner.P1 else Owner.P1
        player_cells: list[tuple[int, int]] = []
        opponent_cells: list[tuple[int, int]] = []
        for row in range(state.size):
            for col in range(state.size):
                owner = state.board[row][col].owner
                if owner is player:
                    player_cells.append((row, col))
                elif owner is opponent:
                    opponent_cells.append((row, col))

        if not player_cells:
            return ()

        legal_colors: set[int] = set()
        touches_opponent = False
        for row, col in player_cells:
            for next_row, next_col in orthogonal_neighbors(row, col, state.size):
                neighbor = state.board[next_row][next_col]
                if neighbor.owner is Owner.NEUTRAL:
                    legal_colors.add(neighbor.color)
                elif neighbor.owner is opponent:
                    touches_opponent = True

        if touches_opponent and opponent_cells:
            opponent_color = state.board[opponent_cells[0][0]][opponent_cells[0][1]].color
            legal_colors.add(opponent_color)

        return tuple(Move(color) for color in sorted(legal_colors))

def orthogonal_neighbors(row: int, col: int, size: int) -> list[tuple[int, int]]:
    neighbors = []
    if row > 0:
        neighbors.append((row - 1, col))
    if row + 1 < size:
        neighbors.append((row + 1, col))
    if col > 0:
        neighbors.append((row, col - 1))
    if col + 1 < size:
        neighbors.append((row, col + 1))
    return neighbors

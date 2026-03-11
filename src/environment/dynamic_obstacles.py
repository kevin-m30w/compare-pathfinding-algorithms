import random
from typing import Iterable, Optional, Set, Tuple, Any

Coordinate = Tuple[int, int]


def add_dynamic_obstacles(
    grid: Any,
    count: int = 3,
    forbidden: Optional[Iterable[Coordinate]] = None,
) -> None:
    """
    Randomly turn some walkable cells into obstacles during the simulation.

    Parameters
    ----------
    grid : object
        Grid object that has 'size' and 'grid' attributes.
    count : int
        How many new obstacles to try to place.
    forbidden : iterable of (int, int), optional
        Cells that must never be turned into obstacles
        (for example, the NPC's current position or the goal).
    """
    size = grid.size
    forbidden_set: Set[Coordinate] = set(forbidden or [])

    attempts = 0
    placed = 0

    # Try several times to place the requested number of obstacles.
    # We stop if we either placed enough, or tried too many times.
    while placed < count and attempts < count * 10:
        attempts += 1

        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        coord = (x, y)

        # Skip cells that are forbidden or already blocked.
        if coord in forbidden_set:
            continue
        if grid.grid[x][y] == 1:
            continue

        grid.grid[x][y] = 1
        placed += 1
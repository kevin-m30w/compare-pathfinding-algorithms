from collections import deque
from typing import Deque, Dict, List, Optional, Set, Tuple, Any

Coordinate = Tuple[int, int]


def get_neighbors(node: Coordinate) -> List[Coordinate]:
    """
    Return all neighbor cells around 'node' (8‑way movement).
    """
    x, y = node

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
        (1, 1),
        (1, -1),
        (-1, 1),
        (-1, -1),
    ]

    return [(x + dx, y + dy) for dx, dy in directions]


def reconstruct_path(came_from: Dict[Coordinate, Coordinate], current: Coordinate) -> List[Coordinate]:
    """
    Rebuild the full path from start to goal by following the 'came_from' links.
    """
    path: List[Coordinate] = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def bfs(grid: Any, start: Coordinate, goal: Coordinate) -> Optional[List[Coordinate]]:
    """
    Breadth‑First Search on a grid (works best for unweighted graphs).
    """
    queue: Deque[Coordinate] = deque([start])

    came_from: Dict[Coordinate, Coordinate] = {}
    visited: Set[Coordinate] = {start}

    while queue:
        current = queue.popleft()

        # Count how many nodes are expanded (used later as a metric).
        if hasattr(grid, "nodes_explored"):
            grid.nodes_explored += 1

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current):
            if not grid.is_walkable(neighbor):
                continue

            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)

    return None
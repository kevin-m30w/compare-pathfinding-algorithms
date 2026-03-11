import heapq
import math
from typing import Dict, List, Optional, Tuple, Any

Coordinate = Tuple[int, int]


def heuristic(a: Coordinate, b: Coordinate) -> float:
    """
    Heuristic function used by A* to estimate distance between two cells.

    Here we use Euclidean distance (straight‑line distance). For a strict
    4‑direction grid you could use Manhattan distance instead, but with
    diagonal movement allowed this works well.
    """
    return math.dist(a, b)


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


def astar(grid: Any, start: Coordinate, goal: Coordinate) -> Optional[List[Coordinate]]:
    """
    Classic A* pathfinding on a grid.

    - grid  : object with an 'is_walkable((x, y))' method
    - start : starting cell
    - goal  : target cell

    Returns a list of coordinates from start to goal, or None if no path exists.
    """
    open_set: List[Tuple[float, Coordinate]] = []
    heapq.heappush(open_set, (0.0, start))

    came_from: Dict[Coordinate, Coordinate] = {}
    g_score: Dict[Coordinate, float] = {start: 0.0}

    while open_set:
        _, current = heapq.heappop(open_set)

        # Count how many nodes are expanded (used later as a metric).
        if hasattr(grid, "nodes_explored"):
            grid.nodes_explored += 1

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current):
            if not grid.is_walkable(neighbor):
                continue

            # Cost from start to this neighbor through 'current'.
            tentative = g_score[current] + heuristic(current, neighbor)

            if neighbor not in g_score or tentative < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative

                f = tentative + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f, neighbor))

    return None
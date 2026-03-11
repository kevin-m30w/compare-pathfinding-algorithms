import heapq
from typing import Dict, List, Optional, Tuple, Any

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


def dijkstra(grid: Any, start: Coordinate, goal: Coordinate) -> Optional[List[Coordinate]]:
    """
    Dijkstra's algorithm for shortest paths on a grid with uniform edge costs.
    """
    queue: List[Tuple[int, Coordinate]] = []
    heapq.heappush(queue, (0, start))

    came_from: Dict[Coordinate, Coordinate] = {}
    cost: Dict[Coordinate, int] = {start: 0}

    while queue:
        current_cost, current = heapq.heappop(queue)

        # Count how many nodes are expanded (used later as a metric).
        if hasattr(grid, "nodes_explored"):
            grid.nodes_explored += 1

        if current == goal:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current):
            if not grid.is_walkable(neighbor):
                continue

            new_cost = cost[current] + 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                came_from[neighbor] = current

                heapq.heappush(queue, (new_cost, neighbor))

    return None
import time
import tracemalloc
from typing import Any, Callable, Dict, List, Optional, Tuple

def measure_algorithm(
    simulate_func: Callable[[Any, Callable, Tuple[int, int], Tuple[int, int]], Optional[List[Tuple[int, int]]]],
    grid: Any,
    algorithm: Callable,
    start: Tuple[int, int],
    goal: Tuple[int, int],
) -> Dict[str, Any]:
    """
    Measure how a pathfinding algorithm performs when used inside the NPC simulation.

    Parameters
    ----------
    simulate_func : callable
        Function that runs the NPC simulation using the given algorithm
        (for example, simulate_npc).
    grid : object
        Grid object that contains the map (walkable and blocked cells).
    algorithm : callable
        Pathfinding algorithm function (A*, Dijkstra, BFS, ...).
    start, goal : (int, int)
        Start and goal coordinates on the grid.

    Returns
    -------
    dict with keys:
        - time_ms        : execution time in milliseconds
        - memory_kb      : peak memory usage in kilobytes
        - path           : final path returned by the simulation
        - nodes_explored : how many nodes were expanded by the algorithm
    """

    # Start tracking memory usage.
    tracemalloc.start()

    # Use a high‑precision timer to measure how long the simulation takes.
    start_time = time.perf_counter()

    path = simulate_func(grid, algorithm, start, goal)

    end_time = time.perf_counter()

    # Get peak memory usage during the measurement.
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Some grids (like our Grid class) track how many nodes were explored.
    nodes_explored = getattr(grid, "nodes_explored", 0)

    return {
        "time_ms": (end_time - start_time) * 1000,
        "memory_kb": peak / 1024,
        "path": path,
        "nodes_explored": nodes_explored,
    }


def path_turns(path: Optional[List[Tuple[int, int]]]) -> int:
    """
    Count how many times the direction changes along the path.

    This is used as a simple measure for how smooth the NPC movement looks:
    fewer turns usually means smoother movement.
    """
    if not path or len(path) < 3:
        return 0

    turns = 0

    for i in range(2, len(path)):
        x1, y1 = path[i - 2]
        x2, y2 = path[i - 1]
        x3, y3 = path[i]

        # Direction of step 1 and step 2.
        d1 = (x2 - x1, y2 - y1)
        d2 = (x3 - x2, y3 - y2)

        if d1 != d2:
            turns += 1

    return turns
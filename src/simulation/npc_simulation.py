from typing import Callable, List, Optional, Tuple, Any

from environment.dynamic_obstacles import add_dynamic_obstacles

Coordinate = Tuple[int, int]

def simulate_npc(
    grid: Any,
    algorithm: Callable[[Any, Coordinate, Coordinate], Optional[List[Coordinate]]],
    start: Coordinate,
    goal: Coordinate,
    obstacle_interval: int = 5,
) -> Optional[List[Coordinate]]:
    """
    Simulate an NPC moving from start to goal on a grid while obstacles can appear.

    The NPC:
      1. Uses the given pathfinding algorithm to get a path.
      2. Walks along the path step by step.
      3. Every 'obstacle_interval' steps, we add new dynamic obstacles to the grid.
      4. If the next step becomes blocked, the NPC stops and re‑plans from there.
    """

    current: Coordinate = start
    full_path: List[Coordinate] = [current]

    step_count = 0

    # Reset the node exploration counter for this simulation run (if present).
    if hasattr(grid, "nodes_explored"):
        grid.nodes_explored = 0

    while current != goal:
        # Compute a path from the current position to the goal.
        path = algorithm(grid, current, goal)

        # If the algorithm cannot find a path, the simulation fails.
        if path is None:
            return None

        # Walk along the path one cell at a time.
        for next_node in path[1:]:
            step_count += 1

            # Periodically introduce new obstacles to simulate a changing world.
            if step_count % obstacle_interval == 0:
                add_dynamic_obstacles(grid, 2, forbidden={current, goal})

            # If the next cell is no longer walkable (blocked by a new obstacle),
            # stop following this path and trigger a re‑plan in the next loop.
            if not grid.is_walkable(next_node):
                break

            current = next_node
            full_path.append(current)

            if current == goal:
                return full_path

    return full_path
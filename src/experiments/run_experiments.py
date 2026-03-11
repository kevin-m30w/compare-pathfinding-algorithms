import pandas as pd

from environment.grid import Grid
from algorithms.astar import astar
from algorithms.dijkstra import dijkstra
from algorithms.bfs import bfs
from metrics.metrics import measure_algorithm, path_turns
from simulation.npc_simulation import simulate_npc

def run_experiments(runs: int = 100) -> None:
    """
    Run multiple experiments for each algorithm and map type and save the results.

    For every combination of:
      - map type  : open, random (obstacle‑dense), maze
      - algorithm : A*, Dijkstra, BFS

    we run the NPC simulation 'runs' times with random start/goal positions.
    Each run records:
      - execution time
      - peak memory
      - path length
      - number of turns (path smoothness)

    All results are written to 'results.csv'.
    """

    algorithms = {
        "A*": astar,
        "Dijkstra": dijkstra,
        "BFS": bfs,
    }

    # Three environment types: open, obstacle‑dense (random), and maze‑like.
    map_types = ["open", "random", "maze"]

    results = []

    for map_type in map_types:
        for algo_name, algo in algorithms.items():
            for _ in range(runs):
                # Use a 100x100 grid as requested.
                grid = Grid(size=100, map_type=map_type)

                start = grid.random_empty_cell()
                goal = grid.random_empty_cell()

                # Measure performance of this algorithm inside the NPC simulation.
                result = measure_algorithm(
                    simulate_npc,
                    grid,
                    algo,
                    start,
                    goal,
                )

                path = result["path"]

                # If no valid path was found, skip this run.
                if path is None:
                    continue

                results.append(
                    {
                        "algorithm": algo_name,
                        "map_type": map_type,
                        "time_ms": result["time_ms"],
                        "memory_kb": result["memory_kb"],
                        "path_length": len(path),
                        "turns": path_turns(path),
                        "nodes_explored": result["nodes_explored"],
                    }
                )

    df = pd.DataFrame(results)
    df.to_csv("results.csv", index=False)

    print("Experiments complete → results.csv created")
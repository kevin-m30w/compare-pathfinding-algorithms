"""
Main entry point for running experiments and visualizing the results.

This file:
  1. Runs all experiments (multiple map types × algorithms).
  2. Loads the generated 'results.csv'.
  3. Shows simple bar charts comparing algorithms for each metric.
"""

import pandas as pd
import matplotlib.pyplot as plt

from experiments.run_experiments import run_experiments

def main() -> None:
    # Step 1: run the experiments and generate 'results.csv'.
    run_experiments()

    # Step 2: load the results into a DataFrame.
    df = pd.read_csv("results.csv")

    # Step 3: for each metric, show a bar chart grouped by algorithm and map type.
    for metric in ["time_ms", "memory_kb", "path_length", "turns", "nodes_explored"]:
        (
            df.groupby(["algorithm", "map_type"])[metric]
            .mean()
            .unstack()
            .plot(kind="bar")
        )

        plt.title(f"{metric} comparison")
        plt.ylabel(metric)
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    main()
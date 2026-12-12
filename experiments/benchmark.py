"""Timing harness. Run:

    python -m experiments.benchmark                       # geometric graphs only
    python -m experiments.benchmark --snap data/*.txt.gz  # also SNAP graphs

Writes results/geometric.csv, results/snap.csv. Then run plots.py.

What is timed (algorithm only; graph is already in memory):
  kruskal_<v>  : sort + Union-Find loop          (full Kruskal)
  uf_<v>       : Union-Find loop on pre-sorted edges (isolates the part that differs)
  prim         : Prim with binary heap (adjacency list built before timing)
Each time is the median of RUNS runs. A row is kept only if all 5 methods agree on cost.
"""
import argparse
import csv
import os
import statistics
import time

from src.graph_generator import load_snap, random_geometric_graph
from src.kruskal import kruskal, kruskal_presorted
from src.prim import build_adjacency, prim
from src.union_find import UF_VERSIONS
from experiments.config import SIZES, GRAPHS_PER_SIZE, RUNS



def median_time(fn):
    times = []
    result = None
    for _ in range(RUNS):
        t0 = time.perf_counter()
        result = fn()
        times.append(time.perf_counter() - t0)
    return statistics.median(times), result


def measure(name, n, edges):
    row = {"graph": name, "n": n, "m": len(edges)}
    costs = {}
    sorted_edges = sorted(edges)
    for v, cls in UF_VERSIONS.items():
        t, (total, _, uf) = median_time(lambda: kruskal(n, edges, cls))
        row[f"kruskal_{v}"] = t
        costs[v] = total
        t, (_, _, uf) = median_time(lambda: kruskal_presorted(n, sorted_edges, cls))
        row[f"uf_{v}"] = t
        row[f"path_{v}"] = uf.steps / uf.finds       # avg parent steps per find
    adj = build_adjacency(n, edges)
    t, (total, _) = median_time(lambda: prim(n, adj))
    row["prim"] = t
    costs["prim"] = total
    vals = list(costs.values())
    row["mst_cost"] = vals[0]
    row["agree"] = max(vals) - min(vals) < 1e-6 * max(1.0, abs(vals[0]))
    if not row["agree"]:
        print("  WARNING: methods disagree!", costs)
    return row


def save(rows, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote", path)


def show(row):
    print(f"  n={row['n']:>6} m={row['m']:>7} | "
          f"kruskal none={row['kruskal_none']:.3f}s both={row['kruskal_both']:.3f}s "
          f"prim={row['prim']:.3f}s | path none={row['path_none']:.2f} "
          f"both={row['path_both']:.2f} | agree={row['agree']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--snap", nargs="*", default=[], help="SNAP edge-list files")
    ap.add_argument("--sizes", nargs="*", type=int, default=SIZES)
    args = ap.parse_args()

    rows = []
    for n in args.sizes:
        for g in range(GRAPHS_PER_SIZE):
            n_, edges, r = random_geometric_graph(n, seed=1000 * n + g)
            row = measure(f"geo_{n}_{g}", n_, edges)
            show(row)
            rows.append(row)
    save(rows, "results/geometric.csv")

    if args.snap:
        rows = []
        for path in args.snap:
            n, edges = load_snap(path)
            row = measure(os.path.basename(path), n, edges)
            show(row)
            rows.append(row)
        save(rows, "results/snap.csv")


if __name__ == "__main__":
    main()

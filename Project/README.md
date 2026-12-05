# COMP 7010 Group 3: How much do Union-Find tricks speed up Kruskal?

Kruskal's MST with four Union-Find versions (none, rank only, compression only, both),
compared with Prim (binary heap), on random geometric graphs and SNAP graphs.

## Install
Python 3.9+.
```
pip install matplotlib networkx      # networkx is used ONLY to check answers
```

## Run
```
python test_correctness.py    # hand-built graph + 20 random graphs, checked against networkx
python experiments.py         # geometric graphs n = 500 ... 20,000  (about 2 minutes)
python plots.py               # makes results/*.png and results/summary.md
```
To reproduce the main plot in one command:
```
python experiments.py && python plots.py
```

### SNAP graphs (optional)
Download from https://snap.stanford.edu/data/ into `data/`, for example
`facebook_combined.txt.gz` (ego-Facebook), `ca-GrQc.txt.gz`, `ca-HepTh.txt.gz`. Then:
```
python experiments.py --snap data/*.txt.gz
```
SNAP edges have no costs, so each edge gets a random cost in (0, 1] (fixed seed).
SNAP graphs may be disconnected; Kruskal and Prim then both return a minimum spanning forest.

## Files
| File | What it does |
|---|---|
| `unionfind.py` | The 4 Union-Find versions; each counts parent steps per find |
| `mst.py` | Kruskal (any Union-Find) and Prim (binary heap) |
| `graphs.py` | Random geometric graph generator, SNAP loader |
| `experiments.py` | Timing harness: median of 5 runs, 3 graphs per size, checks all 5 methods agree |
| `plots.py` | Plots + summary table |
| `test_correctness.py` | Correctness checks |

## Method notes
- Only the algorithm is timed (`time.perf_counter`), after the graph is in memory.
- `kruskal_*` = sort + Union-Find. `uf_*` = Union-Find loop on pre-sorted edges
  (isolates the only part that differs between the four versions).
- Sorting uses Python's `sorted`, and Prim uses Python's `heapq` binary heap. Both
  are library primitives written in C, so the Kruskal-vs-Prim comparison is fair.
  The Kruskal, Union-Find and Prim logic is our own code.
- A result counts only if all 5 methods give the same total MST cost.

# Union-Find Performance Study

**COMP 7010 Advanced Algorithms, Fall 2026 · Group 3**
Minh Hoang, Charles Pierre Plaisir, Edwin Lemus

**Question:** How much do union by rank and path compression speed up Kruskal's
minimum spanning tree algorithm, and how does Kruskal then compare with Prim?

**Answer in one line:** both tricks keep every `find` at about one parent step.
That makes Kruskal 12× faster on a 20,000-vertex geometric graph and 60–139× faster
on three real SNAP networks. With both tricks, Kruskal runs at about the same speed as Prim.

## Reproduce the main plot (one command)

From the repository root, after installing the requirements:

```bash
python3 -m experiments.benchmark && python3 -m experiments.plots
```

This runs all 18 geometric graphs (n = 500 to 20,000, 3 graphs per size, 5 runs each),
then writes `results/find_path.png` (the main plot), `results/runtime.png`,
`results/uf_only.png` and `results/summary.md`. It takes about 2–3 minutes on a laptop.

> On macOS and Linux use `python3`. On Windows use `python` or `py`.

## Installation

Requires Python 3.9 or newer (tested with Python 3.14).

```bash
git clone https://github.com/Plaisir93/union-find-performance-study.git
cd union-find-performance-study
python3 -m pip install -r requirements.txt
```

Matplotlib is used for the plots, and NetworkX only to check our MST costs.
All algorithms use Python's standard library only.

## Running everything

Run every command from the repository root.

| Step | Command | What it does |
|---|---|---|
| 1. Unit tests | `python3 -m unittest discover -s tests -v` | 19 tests for Union-Find, Kruskal and Prim |
| 2. Correctness checks | `python3 -m experiments.correctness_tests` | Hand-built graph + 20 random graphs checked against NetworkX |
| 3. Geometric experiments | `python3 -m experiments.benchmark` | Writes `results/geometric.csv` |
| 4. Add SNAP experiments | `python3 -m experiments.benchmark --snap data/facebook_combined.txt.gz data/ca-GrQc.txt.gz data/ca-HepTh.txt.gz` | Also writes `results/snap.csv` |
| 5. Plots and summary | `python3 -m experiments.plots` | Writes the three PNG plots and `results/summary.md` |

For a quick test run, add `--sizes 500` to step 3 or 4.
Steps 3–5 overwrite `results/`, so copy that folder first to keep earlier results.

## What is measured

- **Five methods:** Kruskal with four Union-Find versions (no tricks, rank only,
  compression only, both) and Prim with a binary heap.
- **Times:** full Kruskal (sort + Union-Find), the Union-Find loop alone on pre-sorted
  edges, and Prim. Each is the median of 5 runs, timed with `time.perf_counter()`
  after the graph is in memory.
- **Find path length:** average parent steps per `find`.
- **Correctness:** a result is kept only if all five methods return the same total
  MST (or spanning forest) cost.

Details: [docs/experimental-design.md](docs/experimental-design.md) ·
[docs/algorithms.md](docs/algorithms.md)

## Repository structure

```text
src/
  union_find/          four Union-Find versions (basic, union_by_rank,
                       path_compression, optimized)
  kruskal.py           Kruskal (any Union-Find version) + pre-sorted variant
  prim.py              lazy Prim with a binary heap
  graph_generator.py   random geometric graphs + SNAP loader
experiments/
  benchmark.py         timing harness
  config.py            sizes, graphs per size, runs
  correctness_tests.py correctness checks
  plots.py             plots + summary table
tests/                 19 unit tests
data/                  SNAP datasets (see data/README.md)
results/               CSV results, plots, summary
docs/                  proposal, algorithms, experimental design, references
```

## Data

The geometric graphs are generated with fixed seeds, so every run gets the same graphs.

The three real graphs come from the Stanford Large Network Dataset Collection (SNAP),
and are included in `data/` so you don't need to download them:

| Dataset | Vertices | Edges used | Source |
|---|---|---|---|
| ego-Facebook | 4,039 | 88,234 | [snap.stanford.edu/data/ego-Facebook.html](https://snap.stanford.edu/data/ego-Facebook.html) |
| ca-GrQc | 5,242 | 14,484 | [snap.stanford.edu/data/ca-GrQc.html](https://snap.stanford.edu/data/ca-GrQc.html) |
| ca-HepTh | 9,877 | 25,973 | [snap.stanford.edu/data/ca-HepTh.html](https://snap.stanford.edu/data/ca-HepTh.html) |

The loader removes duplicate edges and self-loops (12 in ca-GrQc, 25 in ca-HepTh) and
gives each edge a random cost with a fixed seed. Citation: J. Leskovec and A. Krevl,
*SNAP Datasets: Stanford Large Network Dataset Collection*, 2014.

## Results

The CSV files and plots in `results/` are the ones used in our report and slides.
They were produced on a MacBook Air with Python 3.14. Your absolute times will differ,
but the ratios between methods should be similar.

![Average find path length](results/find_path.png)

## License

See [LICENSE](LICENSE).

# Experimental Design

## 1. Research Question

How much do union by rank and path compression improve the
performance of Kruskal's minimum spanning tree algorithm,
and how does its performance compare with Prim's algorithm?

## 2. Research Objectives

- Measure the performance of four Union-Find variants.
- Evaluate the individual and combined effects of union by rank
  and path compression.
- Separate edge-sorting costs from Union-Find processing costs.
- Compare Kruskal's performance with Prim's algorithm.
- Evaluate performance on synthetic and real-world graph structures.

## 3. Experimental Variables

### Independent variables

- Union-Find optimization strategy.
- Graph size.
- Graph structure.
- MST algorithm.

### Dependent variables

- Kruskal execution time.
- Presorted Kruskal execution time.
- Prim execution time.
- Average parent-pointer traversals per find operation.
- Agreement between computed MST or minimum spanning forest costs.

### Controlled variables

- Identical graph inputs across algorithm variants.
- Deterministic random seeds.
- Number of timing repetitions.
- Consistent timing mechanism.
- Identical edge weights within each graph comparison.

## 4. Experimental Configuration

The default configuration is defined in `experiments/config.py`.

| Parameter | Value |
|---|---|
| Graph sizes | 500, 1000, 2000, 5000, 10000, 20000 |
| Graphs per size | 3 |
| Timing repetitions | 5 |
| Timing statistic | Median |
| Synthetic graph instances | 18 |
| Union-Find variants | 4 |
| Baseline algorithm | Prim |

## 5. Dataset Selection

### Synthetic graphs

Random geometric graphs are generated using uniformly distributed
points and distance-based edges.

The connection radius is increased when necessary to ensure
graph connectivity.

### Real-world graphs

Three datasets from the Stanford Network Analysis Project
(SNAP) are included:

- ca-GrQc
- ca-HepTh
- facebook_combined

Pseudorandom edge weights are assigned using a fixed seed.

See [Dataset documentation](../data/README.md) for details.

## 6. Measurement Procedure

For each graph:

1. Generate or load the graph.
2. Execute Kruskal with each of the four Union-Find variants.
3. Execute presorted Kruskal with each Union-Find variant.
4. Construct the adjacency list and execute Prim.
5. Repeat each timed operation five times.
6. Record the median execution time.
7. Record Union-Find parent-pointer traversal statistics.
8. Compare the computed MST or forest costs.
9. Save the measurements to CSV files.

Execution time is measured using Python's `time.perf_counter()`.

Graph generation and loading are excluded from algorithm timing.
Prim's adjacency-list construction is also excluded.

## 7. Performance Metrics

| CSV field | Description |
|---|---|
| graph | Graph identifier |
| n | Number of vertices |
| m | Number of edges |
| kruskal_* | Kruskal execution time including sorting |
| uf_* | Presorted Kruskal execution time |
| path_* | Average root-discovery traversals per find |
| prim | Prim execution time |
| mst_cost | Recorded minimum spanning tree or forest cost |
| agree | Whether all five MST methods agree |

Execution times are recorded in seconds.

The presorted Kruskal measurement includes the processing loop
and Union-Find operations, rather than measuring individual
Union-Find operations in isolation.

## 8. Correctness Validation

Correctness is evaluated using:

- Automated unit tests.
- A hand-built graph with a known MST cost.
- Twenty randomly generated graphs.
- Independent comparison with NetworkX.

Benchmark rows include an agreement indicator. Rows with
disagreement must be investigated before being used to support
research conclusions.

## 9. Experimental Outputs

| Output | Purpose |
|---|---|
| results/geometric.csv | Synthetic graph measurements |
| results/snap.csv | Real-world graph measurements |
| results/runtime.png | Algorithm runtime comparison |
| results/uf_only.png | Presorted Kruskal comparison |
| results/find_path.png | Union-Find traversal comparison |
| results/summary.md | Experimental summary |

## 10. Threats to Validity

- Execution times depend on hardware, operating system,
  Python version, and background processes.
- Sorting and heap operations have different implementation costs.
- Prim's adjacency-list construction is excluded from timing,
  while full Kruskal timing includes edge sorting.
- Randomly assigned SNAP edge weights may not represent
  naturally occurring relationships.
- Random geometric graphs do not represent every graph structure.
- Parent-pointer traversal counts exclude the compression update pass.
- A limited number of graph instances may affect generalizability.

## 11. Reproducibility

Reproducibility is supported through:

- Deterministic random seeds.
- Centralized experimental configuration.
- Version-specific dependency requirements.
- Included real-world datasets.
- Automated correctness tests.
- Retained CSV measurements and generated visualizations.

Identical execution times across different environments
are not guaranteed.

The original project was developed using Python 3.9.
The reorganized implementation has been tested using Python 3.14.7.
Python 3.9 syntax compatibility has been checked, but runtime
compatibility remains to be validated.

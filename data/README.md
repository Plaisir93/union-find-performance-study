# Datasets

This directory contains real-world graph datasets from the Stanford
Network Analysis Project (SNAP), used to evaluate Kruskal's and Prim's
minimum spanning tree algorithms.

## Included datasets

| Dataset | Vertices | Edges |
|---|---:|---:|
| ca-GrQc.txt.gz | 5,242 | 14,484 |
| ca-HepTh.txt.gz | 9,877 | 25,973 |
| facebook_combined.txt.gz | 4,039 | 88,234 |

The counts above were verified using the project's graph loader.

## Data preprocessing

The graph loader in `src/graph_generator.py`:

- Reads compressed graph files.
- Maps vertex identifiers to consecutive integers.
- Removes self-loops and duplicate undirected edges.
- Assigns pseudorandom edge weights using a fixed seed.

Disconnected graphs are evaluated as minimum spanning forests.

## Data source

Stanford Network Analysis Project (SNAP):
https://snap.stanford.edu/data/

## Synthetic datasets

Random geometric graphs are generated programmatically by
`src/graph_generator.py` and do not require external dataset files.

## Running experiments

From the repository root:

```powershell
python -m experiments.benchmark --snap data/ca-GrQc.txt.gz data/ca-HepTh.txt.gz data/facebook_combined.txt.gz
```

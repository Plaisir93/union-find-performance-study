# Union-Find Performance Study

## COMP 7010 - Group 3

**Research Title:** How much does union by rank and path
compression speed up Kruskal's algorithm?

## Overview

This experimental research project investigates the performance
impact of Union-Find optimizations in Kruskal's minimum spanning
tree (MST) algorithm and compares its performance with Prim's
algorithm using a binary heap.

The evaluation uses synthetic random geometric graphs and
real-world graph datasets from the Stanford Network Analysis
Project (SNAP).

## Research Questions

1. As graph size increases, how much do union by rank and path
   compression reduce Kruskal's execution time and the average
   number of parent-pointer traversals per find operation?

2. How does Kruskal's algorithm with both optimizations compare
   with Prim's algorithm using a binary heap?

## Algorithm Implementations

| Algorithm | Union by rank | Path compression |
|---|---|---|
| Kruskal - Naive | No | No |
| Kruskal - Rank only | Yes | No |
| Kruskal - Compression only | No | Yes |
| Kruskal - Combined | Yes | Yes |
| Prim - Binary heap | N/A | N/A |

See [Algorithm Documentation](docs/algorithms.md) for implementation
details and theoretical complexity.

## Repository Structure

```text
union-find-performance-study/
|
|-- data/
|   |-- README.md
|   |-- ca-GrQc.txt.gz
|   |-- ca-HepTh.txt.gz
|   `-- facebook_combined.txt.gz
|
|-- docs/
|   |-- algorithms.md
|   |-- experimental-design.md
|   |-- project-proposal.md
|   `-- references.md
|
|-- experiments/
|   |-- benchmark.py
|   |-- config.py
|   |-- correctness_tests.py
|   `-- plots.py
|
|-- results/
|   |-- find_path.png
|   |-- geometric.csv
|   |-- runtime.png
|   |-- snap.csv
|   |-- summary.md
|   `-- uf_only.png
|
|-- src/
|   |-- graph_generator.py
|   |-- kruskal.py
|   |-- prim.py
|   `-- union_find/
|       |-- __init__.py
|       |-- basic.py
|       |-- optimized.py
|       |-- path_compression.py
|       `-- union_by_rank.py
|
|-- tests/
|   |-- test_kruskal.py
|   |-- test_prim.py
|   `-- test_union_find.py
|
|-- .gitignore
|-- LICENSE
|-- README.md
`-- requirements.txt
```

## Installation

### Prerequisites

- Python 3.9 or newer is the compatibility target.
- Git.
- pip.

The original project was developed using Python 3.9.
The reorganized implementation has been tested using Python 3.14.7.

Python 3.9 syntax compatibility has been verified.
Runtime compatibility with older Python versions remains to be tested.

A currently supported Python version is recommended for new installations.

### Clone the repository

```bash
git clone https://github.com/Plaisir93/union-find-performance-study.git
cd union-find-performance-study
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

The requirements file uses Python-version-specific dependency
selections.

External libraries:

- Matplotlib: experimental charts and visualizations.
- NetworkX: independent correctness validation.

The core algorithm implementations use Python's standard library.

## Running the Project

Execute the following commands from the repository root.

### 1. Run automated unit tests

```bash
python -m unittest discover -s tests -v
```

### 2. Run experimental correctness checks

```bash
python -m experiments.correctness_tests
```

These checks evaluate a hand-built graph and 20 random graphs,
with independent validation using NetworkX when installed.

### 3. Run synthetic graph experiments

```bash
python -m experiments.benchmark
```

The default experiment evaluates graph sizes of 500, 1000,
2000, 5000, 10000, and 20000 vertices.

To evaluate selected graph sizes:

```bash
python -m experiments.benchmark --sizes 500 1000
```

### 4. Include real-world SNAP experiments

```bash
python -m experiments.benchmark --snap data/ca-GrQc.txt.gz data/ca-HepTh.txt.gz data/facebook_combined.txt.gz
```

The three datasets are included in the repository.

Disconnected graphs are evaluated as minimum spanning forests.

See [Dataset Documentation](data/README.md) for details.

### 5. Generate research visualizations

```bash
python -m experiments.plots
```

The benchmark and plotting commands write to the results directory.
Back up existing results before running new experiments if you
want to preserve earlier measurements.

## Experimental Methodology

| Parameter | Configuration |
|---|---|
| Synthetic graph sizes | 500 to 20000 vertices |
| Graphs per size | 3 |
| Synthetic graph instances | 18 |
| Timing repetitions | 5 |
| Timing statistic | Median |
| Union-Find variants | 4 |
| Comparison algorithm | Prim |
| Timing mechanism | time.perf_counter() |

The experiments measure:

- Kruskal execution time, including edge sorting.
- Presorted Kruskal execution time.
- Prim execution time, excluding adjacency-list construction.
- Average root-discovery traversals per find operation.
- Agreement between computed MST or forest costs.

See [Experimental Design](docs/experimental-design.md) for
measurement procedures, controls, and threats to validity.

## Experimental Results

### Algorithm runtime comparison

![Algorithm Runtime](results/runtime.png)

### Presorted Kruskal comparison

![Union-Find Performance](results/uf_only.png)

### Average parent-pointer traversals per find

![Find Path Length](results/find_path.png)

### Raw measurements and summary

- [Synthetic graph results](results/geometric.csv)
- [SNAP graph results](results/snap.csv)
- [Experimental summary](results/summary.md)

The retained results originate from the earlier project
implementation. They have been preserved during repository
restructuring.

Execution times may vary across machines, Python versions,
dependency versions, and operating conditions.

## Correctness Validation

The reorganized implementation has passed:

- 19 automated unit tests.
- Hand-built graph correctness checks.
- 20 random graph comparisons against NetworkX.

These checks provide evidence of correctness for the tested
inputs but do not constitute a formal proof.

## Research Documentation

| Document | Description |
|---|---|
| [Research Proposal](docs/project-proposal.md) | Original research plan and objectives |
| [Algorithms](docs/algorithms.md) | Algorithm implementations and theoretical complexity |
| [Experimental Design](docs/experimental-design.md) | Methodology, measurements, and limitations |
| [Datasets](data/README.md) | Dataset sources and preprocessing |
| [References](docs/references.md) | Academic and technical references |
| [Results Summary](results/summary.md) | Recorded experimental findings |

## Reproducibility

The project supports reproducibility through:

- Deterministic random seeds.
- Centralized experimental configuration.
- Version-specific dependency requirements.
- Included real-world datasets.
- Automated correctness checks.
- Retained experimental measurements and visualizations.

Identical execution times across different environments
are not guaranteed.

## License

See the [LICENSE](LICENSE) file for licensing information.

# References

## 1. Academic References

### [1] Introduction to Algorithms

Cormen, T. H., Leiserson, C. E., Rivest, R. L., and Stein, C.
(2009). *Introduction to Algorithms* (3rd ed.). MIT Press.

Relevant chapters:

- Chapter 21: Data Structures for Disjoint Sets.
- Chapter 23: Minimum Spanning Trees.

Relevance: Union-Find operations, union by rank, path compression,
amortized complexity, Kruskal's algorithm, and Prim's algorithm.

### [2] Stanford Large Network Dataset Collection

Leskovec, J., and Krevl, A. (2014).
*SNAP Datasets: Stanford Large Network Dataset Collection.*

https://snap.stanford.edu/data/

Relevance: Source of the real-world graph datasets used in
the experimental evaluation.

### [3] COMP 7010 Lecture Notes

- Week 1: Amortized analysis.
- Week 3: Prim, Kruskal, and Union-Find.

Relevance: Course material supporting algorithm selection,
complexity analysis, and experimental design.

## 2. Dataset Resources

| Dataset | Source |
|---|---|
| ego-Facebook | https://snap.stanford.edu/data/ego-Facebook.html |
| ca-GrQc | Stanford Large Network Dataset Collection |
| ca-HepTh | Stanford Large Network Dataset Collection |

See [Dataset Documentation](../data/README.md) for graph sizes
and preprocessing details.

## 3. Technical Resources

The following resources provide documentation for the
programming language and libraries used by the implementation.

| Resource | Purpose | Documentation |
|---|---|---|
| Python | Programming language | https://docs.python.org/3/ |
| Python heapq | Binary min-heap operations | https://docs.python.org/3/library/heapq.html |
| Python time | Execution-time measurement | https://docs.python.org/3/library/time.html |
| Python unittest | Automated unit testing | https://docs.python.org/3/library/unittest.html |
| NetworkX | Independent correctness validation | https://networkx.org/documentation/stable/ |
| Matplotlib | Experimental visualization | https://matplotlib.org/stable/ |

## 4. Reference Usage

Academic references support the theoretical background and
research methodology.

Dataset references identify the sources of the real-world graphs.

Technical resources support implementation, testing,
measurement, and visualization.

Experimental findings are derived from the project's recorded
measurements rather than from external reference material.

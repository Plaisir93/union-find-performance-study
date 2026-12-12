# Algorithms

## 1. Overview

This project investigates the performance impact of Union-Find
optimizations in Kruskal's minimum spanning tree (MST) algorithm
and compares its performance with Prim's algorithm.

## 2. Union-Find

Union-Find, also known as Disjoint Set Union (DSU), maintains
a collection of disjoint sets and supports two main operations:

- `find(x)`: identifies the representative of the set containing x.
- `union(a, b)`: merges two sets if they are distinct.

### Implemented variants

| Variant | Union by rank | Path compression | Source file |
|---|---|---|---|
| Naive | No | No | `src/union_find/basic.py` |
| Rank only | Yes | No | `src/union_find/union_by_rank.py` |
| Compression only | No | Yes | `src/union_find/path_compression.py` |
| Combined | Yes | Yes | `src/union_find/optimized.py` |

### Naive Union-Find

Uses parent pointers without balancing or path compression.
Trees can become highly unbalanced, increasing traversal costs.

### Union by Rank

Attaches the root of the lower-rank tree to the root of the
higher-rank tree, limiting tree height.

### Path Compression

Updates parent pointers during find operations so that visited
vertices point directly to their set representative.

### Combined Optimization

Uses both union by rank and path compression to reduce the
amortized cost of Union-Find operations.

## 3. Kruskal's Algorithm

Source: `src/kruskal.py`

Kruskal's algorithm constructs a minimum spanning tree by
processing edges in nondecreasing order of weight.

1. Sort the edges by weight.
2. Initialize a Union-Find structure.
3. Process edges in sorted order.
4. Add an edge if its endpoints belong to different sets.
5. Merge the corresponding sets.
6. Stop when a spanning tree is complete or all edges are processed.

The project also implements a presorted version of Kruskal's
algorithm to isolate Union-Find processing from sorting costs.

## 4. Prim's Algorithm

Source: `src/prim.py`

Prim's algorithm grows a spanning tree by repeatedly selecting
the minimum-weight edge connecting a visited vertex to an
unvisited vertex.

The implementation uses an adjacency list and Python's heapq
module as a binary min-heap.

For disconnected graphs, the implementation processes each
connected component to construct a minimum spanning forest.

## 5. Theoretical Complexity

Let:

- V represent the number of vertices.
- E represent the number of edges.
- alpha(V) represent the inverse Ackermann function.

| Algorithm or operation | Theoretical time complexity |
|---|---|
| Naive Union-Find find | O(V) worst case |
| Union by rank find | O(log V) worst case |
| Path compression only find | O(V) worst case for an individual operation |
| Combined Union-Find | O(alpha(V)) amortized per operation |
| Kruskal with combined optimization | O(V + E log E + E alpha(V)) |
| Prim with lazy binary heap | O(V + E log E) |

The combined Union-Find optimization has nearly constant
amortized operation cost for practical input sizes.

These theoretical bounds describe algorithmic behavior and
do not represent measured execution times.

## 6. Performance Instrumentation

Each Union-Find implementation records:

- `finds`: number of find operations.
- `steps`: number of parent-pointer traversals during root discovery.

Average parent-pointer traversals per find are calculated as:

    average_path_length = steps / finds

The steps counter does not include the additional traversal
performed during the path-compression update pass.

This metric measures root-discovery efficiency rather than
the complete computational cost of a find operation.

## 7. Correctness

All four Kruskal variants and Prim are expected to produce
the same minimum spanning tree or forest cost for the same graph.

Correctness is evaluated through automated unit tests,
hand-built graphs, random geometric graphs, and independent
validation using NetworkX.

# Research Project Proposal

**Course:** COMP 7010

**Group:** Group 3

**Working Title:** How much does union by rank and path compression
speed up Kruskal's algorithm?

**Research Topic:** Example 11 - Union-Find: How much do the tricks matter?

> This document records the original research proposal.
> Planned activities and theoretical expectations should not be
> interpreted as completed work or verified experimental findings.

## 1. Problem Statement

A power company or a campus has to connect many sites at the
lowest total link cost. That cheapest connecting network is a
minimum spanning tree.

Kruskal's algorithm builds it by skipping any link that would
close a loop, and Union-Find is the test that detects the loop.

On a large map, that test runs once per candidate link, so union
by rank and path compression decide whether the computation
stays fast.

Prim's algorithm builds the same kind of tree with a heap,
which gives a second method to compare.

## 2. Research Questions

1. As the graph grows, how much do union by rank and path
   compression reduce Kruskal's running time and the average
   length of a find path?

2. With both optimizations enabled, how does Kruskal's running
   time compare with Prim's algorithm using a binary heap?

## 3. Proposed Algorithms

The project will implement four versions of Kruskal's algorithm,
changing only the Union-Find strategy:

- No union by rank and no path compression.
- Union by rank only.
- Path compression only.
- Both union by rank and path compression.

The fifth method is Prim's algorithm using a binary heap.

### Original theoretical expectations

Let n represent the number of vertices and m represent
the number of edges.

| Algorithm or operation | Expected time complexity |
|---|---|
| Kruskal edge sorting | Theta(m log m) |
| Union-Find without optimizations | O(mn) |
| Union by rank only | O(m log n) |
| Path compression only | O(m log n) |
| Both optimizations | O(m alpha(n)) amortized |
| Prim with a binary heap | O(m log n) |

These are the expectations stated in the original proposal.
Implementation-specific complexity analysis is maintained
separately in [Algorithms](algorithms.md).

## 4. Proposed Datasets

### Random geometric graphs

Generate n points uniformly distributed in the unit square.

An edge connects two points when their Euclidean distance
is at most r. Increase r until the graph is connected.

The proposed graph sizes are:

- 500
- 1,000
- 2,000
- 5,000
- 10,000
- 20,000, if time allows

Several graph instances will be generated at each size.

Edge weights represent Euclidean distances.

### Real-world graphs

Use medium-sized undirected networks from the Stanford Large
Network Dataset Collection (SNAP), including:

- ego-Facebook
- ca-GrQc
- ca-HepTh

Dataset sources:

- https://snap.stanford.edu/data/
- https://snap.stanford.edu/data/ego-Facebook.html

Since the SNAP files do not contain edge weights, positive
random weights will be assigned before the experiments.

## 5. Proposed Measurements

For each graph and each of the five methods:

- Record wall-clock algorithm execution time after the graph
  is loaded into memory.
- Report the median of five runs.
- Record the average number of parent steps per find operation
  for each Union-Find variant.
- Verify that all five methods return the same total edge cost.

Under the original proposal, a result counts only when all
five methods agree.

The first correctness check will use a small hand-built graph.

## 6. Original Team Plan

| Responsibility | Planned work |
|---|---|
| Union-Find and Kruskal | Implement the four Union-Find variants and Kruskal |
| Prim and synthetic graphs | Implement binary-heap Prim and the geometric graph generator |
| SNAP and experimental infrastructure | Load SNAP datasets, assign edge weights, build the timing harness and correctness checks |

### November 17 milestone

The proposed milestone was to achieve:

- Agreement among all five methods on a hand-built graph.
- Agreement on geometric graphs containing up to a few
  thousand vertices.
- One plot of average find-path length versus graph size
  for the four Union-Find variants.

These responsibilities and milestones represent the original
plan, not a verified record of final team contributions.

## 7. Original Research Sources

1. T. H. Cormen, C. E. Leiserson, R. L. Rivest, and C. Stein.
   Introduction to Algorithms, 3rd edition.
   Chapter 21: Disjoint-set structures.
   Chapter 23: Kruskal and Prim.

2. J. Leskovec and A. Krevl.
   SNAP Datasets: Stanford Large Network Dataset Collection,
   2014.
   https://snap.stanford.edu/data/

3. COMP 7010 lecture notes.
   Week 1: Amortized analysis.
   Week 3: Prim, Kruskal, and Union-Find.

## Appendix A: Final Report Requirements

The supplied project instructions identify the following
required sections for the final report:

1. Introduction: the problem and research question.
2. Background: related work and at least three cited sources.
3. Algorithms: description, pseudocode, and correctness
   argument for each algorithm.
4. Analysis: time and space complexity derived for the
   implementation.
5. Experimental setup: data, machine, timing methodology,
   and number of runs.
6. Results: tables and plots, with an explanation of each.
7. Discussion: comparison with theory and limitations.
8. Conclusion: answers to the research questions.
9. AI-use statement and team contribution statement.
10. References.

## Related Documentation

- [Algorithms](algorithms.md)
- [Experimental Design](experimental-design.md)
- [Datasets](../data/README.md)
- [Experimental Results](../results/summary.md)

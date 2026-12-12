"""Correctness checks. Run:  python -m experiments.correctness_tests

1. Hand-built graph whose MST cost we know by hand.
2. Random graphs: all 4 Kruskal versions and Prim give the same total cost,
   and that cost matches networkx (a trusted library, used only for checking).
"""
import random

from src.graph_generator import random_geometric_graph
from src.kruskal import kruskal
from src.prim import build_adjacency, prim
from src.union_find import UF_VERSIONS


def check_hand_built():
    #   0 --1-- 1
    #   |     / |
    #   4   2   5
    #   | /     |
    #   2 --3-- 3
    # MST picks 0-1 (1), 1-2 (2), 2-3 (3)  -> total 6
    n = 4
    edges = [(1, 0, 1), (4, 0, 2), (2, 1, 2), (5, 1, 3), (3, 2, 3)]
    for name, cls in UF_VERSIONS.items():
        total, tree, _ = kruskal(n, edges, cls)
        assert total == 6 and len(tree) == 3, (name, total)
    total, count = prim(n, build_adjacency(n, edges))
    assert total == 6 and count == 3, total
    print("hand-built graph: all 5 methods give 6  OK")


def check_random(trials=20):
    try:
        import networkx as nx
    except ImportError:
        nx = None
    for t in range(trials):
        n, edges, _ = random_geometric_graph(random.Random(t).randint(10, 400), seed=t)
        results = {name: kruskal(n, edges, cls)[0] for name, cls in UF_VERSIONS.items()}
        results["prim"] = prim(n, build_adjacency(n, edges))[0]
        if nx is not None:
            g = nx.Graph()
            g.add_weighted_edges_from((u, v, c) for c, u, v in edges)
            results["networkx"] = sum(
                d["weight"] for _, _, d in nx.minimum_spanning_edges(g, data=True))
        vals = list(results.values())
        assert max(vals) - min(vals) < 1e-9, results
    print(f"{trials} random graphs: all methods agree" + (" with networkx" if nx else "") + "  OK")


if __name__ == "__main__":
    check_hand_built()
    check_random()

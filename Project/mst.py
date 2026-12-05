"""Kruskal (with a pluggable Union-Find) and Prim (with a binary heap).

Graph format used everywhere:
    n      number of vertices, labelled 0..n-1
    edges  list of (cost, u, v), undirected
"""
import heapq


def kruskal(n, edges, uf_class):
    """Return (total_cost, mst_edges, uf).

    1. Sort edges by cost.                        Theta(m log m)
    2. For each edge, add it if its ends are in
       different sets (it does not close a loop). m unions -> 2m finds
    Stop early once we have n-1 edges.
    """
    uf = uf_class(n)
    total = 0.0
    tree = []
    for cost, u, v in sorted(edges):
        if uf.union(u, v):
            total += cost
            tree.append((cost, u, v))
            if len(tree) == n - 1:
                break
    return total, tree, uf


def kruskal_presorted(n, sorted_edges, uf_class):
    """Same as kruskal() but takes edges already sorted.
    Used to time ONLY the Union-Find part (the part that differs between versions)."""
    uf = uf_class(n)
    total = 0.0
    count = 0
    union = uf.union
    for cost, u, v in sorted_edges:
        if union(u, v):
            total += cost
            count += 1
            if count == n - 1:
                break
    return total, count, uf


def build_adjacency(n, edges):
    adj = [[] for _ in range(n)]
    for cost, u, v in edges:
        adj[u].append((cost, v))
        adj[v].append((cost, u))
    return adj


def prim(n, adj):
    """Lazy Prim with a binary heap (Python's heapq). Returns (total_cost, tree_edge_count).

    Grow one tree from vertex 0. The heap holds candidate edges (cost, vertex)
    leaving the tree; pop the cheapest, skip it if the vertex is already in.
    Each edge is pushed at most twice -> O(m log m) = O(m log n).
    If the graph is disconnected, restart from the next unvisited vertex,
    so we get a minimum spanning FOREST (same as Kruskal returns).
    """
    in_tree = [False] * n
    total = 0.0
    count = 0
    for start in range(n):
        if in_tree[start]:
            continue
        in_tree[start] = True
        heap = list(adj[start])
        heapq.heapify(heap)
        while heap:
            cost, v = heapq.heappop(heap)
            if in_tree[v]:
                continue
            in_tree[v] = True
            total += cost
            count += 1
            for item in adj[v]:
                if not in_tree[item[1]]:
                    heapq.heappush(heap, item)
    return total, count

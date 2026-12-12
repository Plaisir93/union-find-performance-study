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

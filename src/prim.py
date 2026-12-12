import heapq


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

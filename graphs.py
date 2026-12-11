"""Graph inputs: random geometric graphs and SNAP files."""
import gzip
import math
import random


def _connected(n, edges):
    """Simple BFS connectivity check (not part of what we time)."""
    adj = [[] for _ in range(n)]
    for _, u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    seen[0] = True
    stack = [0]
    count = 1
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if not seen[y]:
                seen[y] = True
                count += 1
                stack.append(y)
    return count == n


def _geometric_edges(pts, r):
    """All pairs with distance <= r. Uses a grid of r-by-r cells so we only
    compare points in neighbouring cells (much faster than all n^2 pairs)."""
    cells = {}
    for i, (x, y) in enumerate(pts):
        cells.setdefault((int(x / r), int(y / r)), []).append(i)
    r2 = r * r
    edges = []
    for (cx, cy), members in cells.items():
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                other = cells.get((cx + dx, cy + dy))
                if other is None:
                    continue
                for i in members:
                    xi, yi = pts[i]
                    for j in other:
                        if j <= i:
                            continue
                        xj, yj = pts[j]
                        d2 = (xi - xj) ** 2 + (yi - yj) ** 2
                        if d2 <= r2:
                            edges.append((math.sqrt(d2), i, j))
    return edges


def random_geometric_graph(n, seed):
    """n points uniform in the unit square; edge if distance <= r; cost = distance.
    Start r near the connectivity threshold sqrt(ln n / (pi n)) and grow it by 10%
    until the graph is connected. Returns (n, edges, r)."""
    rng = random.Random(seed)
    pts = [(rng.random(), rng.random()) for _ in range(n)]
    r = math.sqrt(math.log(n) / (math.pi * n))
    while True:
        edges = _geometric_edges(pts, r)
        if _connected(n, edges):
            return n, edges, r
        r *= 1.1


def load_snap(path, seed=0):
    """Read a SNAP edge list (.txt or .txt.gz). Lines starting with '#' are comments.
    Vertex ids are relabelled to 0..n-1. Self-loops and duplicate edges are dropped.
    SNAP has no costs, so each edge gets a random cost in (0, 1] (fixed by seed)."""
    opener = gzip.open if path.endswith(".gz") else open
    ids = {}
    seen = set()
    pairs = []
    with opener(path, "rt") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            a, b = line.split()[:2]
            u = ids.setdefault(a, len(ids))
            v = ids.setdefault(b, len(ids))
            if u == v:
                continue
            key = (u, v) if u < v else (v, u)
            if key in seen:
                continue
            seen.add(key)
            pairs.append(key)
    rng = random.Random(seed)
    edges = [(1.0 - rng.random(), u, v) for u, v in pairs]
    return len(ids), edges

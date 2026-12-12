class UFBoth:
    """(iv) Union by rank + path compression. Amortized O(alpha(n)) per op,
    where alpha is the inverse Ackermann function (<= 4 for any real n)."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.steps = 0
        self.finds = 0

    def find(self, x):
        self.finds += 1
        parent = self.parent
        root = x
        while parent[root] != root:
            root = parent[root]
            self.steps += 1
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

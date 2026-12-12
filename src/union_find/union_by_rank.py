class UFRank:
    """(ii) Union by rank only. The shorter tree goes under the taller one,
    so tree height stays <= log2(n). find() is O(log n)."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.steps = 0
        self.finds = 0

    def find(self, x):
        self.finds += 1
        parent = self.parent
        while parent[x] != x:
            x = parent[x]
            self.steps += 1
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra           # make ra the taller root
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

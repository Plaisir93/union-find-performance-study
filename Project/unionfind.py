"""Four Union-Find (disjoint-set) versions.

All four share the same interface:
    uf = SomeUF(n)
    uf.find(x)      -> root of x's set
    uf.union(a, b)  -> True if a and b were in different sets (and merges them)

Each version counts `steps`: the number of parent pointers followed by find().
avg find path length = steps / finds
"""


class UFNaive:
    """(i) No tricks. union() hangs one root under the other, no balancing.
    find() is O(n) worst case, because trees can become long chains."""

    def __init__(self, n):
        self.parent = list(range(n))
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
        self.parent[ra] = rb          # always hang a's root under b's root
        return True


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


class UFCompress:
    """(iii) Path compression only. After find() reaches the root, every node
    on the path is pointed straight at the root. Amortized O(log n) per op."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.steps = 0
        self.finds = 0

    def find(self, x):
        self.finds += 1
        parent = self.parent
        root = x
        while parent[root] != root:   # pass 1: walk up to the root
            root = parent[root]
            self.steps += 1
        while parent[x] != root:      # pass 2: point every node at the root
            parent[x], x = root, parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb          # same naive linking as UFNaive
        return True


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


UF_VERSIONS = {
    "none": UFNaive,
    "rank": UFRank,
    "compress": UFCompress,
    "both": UFBoth,
}

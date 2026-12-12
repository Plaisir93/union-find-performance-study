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

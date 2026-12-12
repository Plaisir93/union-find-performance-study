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

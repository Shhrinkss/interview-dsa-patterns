"""Union-Find (disjoint set union) pattern.

When to use it
--------------
Union-Find tracks which items belong to the same group while groups
keep merging. It answers "are these two already connected?" and "how
many groups are left?" almost in constant time, which makes it the
natural tool for connectivity problems where edges arrive one by one
and a full graph search after each edge would be too slow.

Classic clues: "number of connected components", "redundant
connection", "accounts merge", "are these two nodes in the same
network / friend circle".
"""

from __future__ import annotations


class UnionFind:
    """Disjoint sets over the integers ``0 .. n - 1``.

    Two optimisations keep the trees almost flat: path compression in
    ``find`` and union by size in ``union``. Together they give the
    famous near-constant amortised cost per operation.
    """

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative")
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x: int) -> int:
        """Return the representative (root) of ``x``'s set.

        Time: almost O(1) amortised (inverse Ackermann). Space: O(1).
        """
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the way at the root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        """Merge the sets containing ``a`` and ``b``.

        Returns True if they were in different sets (a merge really
        happened), False if they were already connected -- that False
        is exactly how cycle / redundant-edge problems are detected.

        Time: almost O(1) amortised. Space: O(1).
        """
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.components -= 1
        return True

    def connected(self, a: int, b: int) -> bool:
        """Return True if ``a`` and ``b`` are in the same set.

        Time: almost O(1) amortised. Space: O(1).
        """
        return self.find(a) == self.find(b)


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    """Return how many connected components ``n`` nodes and ``edges`` form.

    Nodes are labelled ``0 .. n - 1``; isolated nodes count as their
    own component. Duplicate edges are harmless.

    Time: O(n + E) almost. Space: O(n).
    """
    uf = UnionFind(n)
    for a, b in edges:
        uf.union(a, b)
    return uf.components


def find_redundant_connection(edges: list[tuple[int, int]]) -> tuple[int, int] | None:
    """Return the first edge that connects two already-connected nodes.

    In a tree plus one extra edge, that edge is the one creating the
    cycle. Returns ``None`` if every edge joins separate components.
    Node labels may start at 1 (as in the classic problem) -- the
    size is inferred from the largest label seen.

    Time: O(E) almost. Space: O(V).
    """
    if not edges:
        return None
    n = max(max(a, b) for a, b in edges) + 1
    uf = UnionFind(n)
    for a, b in edges:
        if not uf.union(a, b):
            return (a, b)
    return None

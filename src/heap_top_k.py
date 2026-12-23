"""Heap / top-K pattern.

When to use it
--------------
When a problem asks for the K largest / smallest / most frequent
items, sorting everything costs O(n log n). A heap of size K keeps
only the current best K candidates: push each item, and whenever the
heap grows past K, throw away the weakest one. That is O(n log K)
time and O(K) space, which matters when K is small and n is huge
(or streaming, so you cannot sort at all).

Python's ``heapq`` is a min-heap, so "K largest" uses it directly
(the smallest of the top K sits on top, ready to be evicted), while
"K smallest" needs negated keys.

Classic clues: "kth largest", "top K frequent", "K closest points",
"merge K sorted lists".
"""

from __future__ import annotations

import heapq
from collections import Counter


def kth_largest(numbers: list[int], k: int) -> int:
    """Return the kth largest value (1-indexed, duplicates count).

    Raises ``ValueError`` if ``k`` is outside ``1..len(numbers)``.

    Time: O(n log k). Space: O(k).
    """
    if k <= 0 or k > len(numbers):
        raise ValueError("k must be between 1 and len(numbers)")
    heap: list[int] = []
    for value in numbers:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def top_k_frequent(numbers: list[int], k: int) -> list[int]:
    """Return the ``k`` most frequent values, most frequent first.

    Ties are broken by the smaller value first, just so the output is
    deterministic. Returns fewer than ``k`` values if there are not
    that many distinct values; ``k <= 0`` returns an empty list.

    Time: O(n log k). Space: O(n) for the counts, O(k) for the heap.
    """
    if k <= 0:
        return []
    counts = Counter(numbers)
    # Min-heap keyed by (count, -value): the top is the weakest of the
    # current top-k, i.e. lowest count, and on a tie the larger value.
    heap: list[tuple[int, int]] = []
    for value, count in counts.items():
        heapq.heappush(heap, (count, -value))
        if len(heap) > k:
            heapq.heappop(heap)
    chosen = [(-neg_value, count) for count, neg_value in heap]
    chosen.sort(key=lambda item: (-item[1], item[0]))
    return [value for value, _ in chosen]


def k_closest_points(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    """Return the ``k`` points closest to the origin, closest first.

    Distance is compared by squared distance -- no need for square
    roots when only the ordering matters. Returns all points (sorted
    by distance) if ``k`` is larger than the number of points;
    ``k <= 0`` returns an empty list.

    Time: O(n log k). Space: O(k).
    """
    if k <= 0:
        return []
    # Max-heap behaviour via negated distance: top = farthest kept.
    heap: list[tuple[int, tuple[int, int]]] = []
    for x, y in points:
        dist_sq = x * x + y * y
        heapq.heappush(heap, (-dist_sq, (x, y)))
        if len(heap) > k:
            heapq.heappop(heap)
    result = [(point, -neg_dist) for neg_dist, point in heap]
    result.sort(key=lambda item: item[1])
    return [point for point, _ in result]

"""Binary search on the answer pattern.

When to use it
--------------
Sometimes the thing you binary-search is not an index in an array but
the *answer itself*. This works when feasibility is monotonic: if a
speed / capacity / size ``x`` works, every larger ``x`` also works
(or the mirror image). Then you write a ``can(x)`` check and binary
search for the smallest ``x`` that passes.

Classic clues: "minimum speed / capacity / days so that ...",
"split into k parts minimising the largest sum", huge answer ranges
that rule out trying every value.
"""

from __future__ import annotations

import math


def min_eating_speed(piles: list[int], hours: int) -> int:
    """Return the minimum bananas-per-hour speed to finish in ``hours``.

    Each hour you pick one pile and eat up to ``speed`` bananas from
    it; a pile smaller than the speed still takes a whole hour.
    Assumes ``hours >= len(piles)`` so a solution exists, and piles
    are positive. Returns 0 for no piles.

    Time: O(n log max(piles)). Space: O(1).
    """
    if not piles:
        return 0
    if hours <= 0:
        raise ValueError("hours must be positive")

    def can_finish(speed: int) -> bool:
        return sum(math.ceil(pile / speed) for pile in piles) <= hours

    low, high = 1, max(piles)  # invariant: answer is in [low, high]
    while low < high:
        mid = (low + high) // 2
        if can_finish(mid):
            high = mid
        else:
            low = mid + 1
    return low


def ship_within_days(weights: list[int], days: int) -> int:
    """Return the minimum ship capacity to ship all weights in ``days``.

    Packages must ship in the given order; each day the ship carries a
    prefix of the remaining packages up to its capacity. Assumes
    ``days >= 1`` and weights are positive. Returns 0 for no packages.

    The capacity can never be below the heaviest single package, and
    never needs to exceed the total weight -- that is the search range.

    Time: O(n log sum(weights)). Space: O(1).
    """
    if not weights:
        return 0
    if days <= 0:
        raise ValueError("days must be positive")

    def can_ship(capacity: int) -> bool:
        used_days = 1
        load = 0
        for weight in weights:
            if load + weight > capacity:
                used_days += 1
                load = 0
            load += weight
        return used_days <= days

    low, high = max(weights), sum(weights)
    while low < high:
        mid = (low + high) // 2
        if can_ship(mid):
            high = mid
        else:
            low = mid + 1
    return low


def split_array_largest_sum(numbers: list[int], k: int) -> int:
    """Split ``numbers`` into ``k`` non-empty parts, minimising the
    largest part sum, and return that minimised largest sum.

    Assumes non-negative numbers and ``1 <= k <= len(numbers)``.
    Returns 0 for an empty list.

    Same shape as the ship problem: guess a cap on each part's sum,
    greedily count how many parts that cap needs, and binary search
    for the smallest cap that needs at most ``k`` parts.

    Time: O(n log sum(numbers)). Space: O(1).
    """
    if not numbers:
        return 0
    if k <= 0 or k > len(numbers):
        raise ValueError("k must be between 1 and len(numbers)")

    def parts_needed(cap: int) -> int:
        parts = 1
        current = 0
        for value in numbers:
            if current + value > cap:
                parts += 1
                current = 0
            current += value
        return parts

    low, high = max(numbers), sum(numbers)
    while low < high:
        mid = (low + high) // 2
        if parts_needed(mid) <= k:
            high = mid
        else:
            low = mid + 1
    return low

"""Two pointers pattern.

When to use it
--------------
Reach for two pointers when the data is sorted (or can be sorted) and
you are looking for a pair / triplet, or when you need to compare or
shrink something from both ends of a sequence. One pointer starts at
each end and they move towards each other; each step throws away a
whole family of pairs, which is how an O(n^2) double loop becomes O(n).

Classic clues: "sorted array", "pair that sums to target",
"palindrome", "container / area between two lines".
"""

from __future__ import annotations


def two_sum_sorted(numbers: list[int], target: int) -> tuple[int, int] | None:
    """Return 0-based indices of two numbers that add up to ``target``.

    Assumes ``numbers`` is sorted in ascending order. Returns ``None``
    when no such pair exists.

    Idea: if the current sum is too small, only moving the left pointer
    right can increase it; if it is too big, only moving the right
    pointer left can decrease it.

    Time: O(n). Space: O(1).
    """
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def is_palindrome(text: str) -> bool:
    """Return True if ``text`` reads the same forwards and backwards.

    Only letters and digits count, and case is ignored, so
    ``"A man, a plan, a canal: Panama"`` is a palindrome.
    An empty string (or one with no letters/digits) returns True.

    Time: O(n). Space: O(1) -- no cleaned copy of the string is built.
    """
    left, right = 0, len(text) - 1
    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        left += 1
        right -= 1
    return True


def max_water_container(heights: list[int]) -> int:
    """Return the largest amount of water two lines can hold.

    ``heights[i]`` is the height of a vertical line at position ``i``.
    The water between lines ``i`` and ``j`` is limited by the shorter
    line: ``min(heights[i], heights[j]) * (j - i)``.

    Idea: start with the widest container. The shorter side is the
    bottleneck, and keeping it while shrinking the width can never
    help, so move the shorter pointer inwards.

    Time: O(n). Space: O(1).
    """
    if len(heights) < 2:
        return 0
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        best = max(best, min(heights[left], heights[right]) * width)
        if heights[left] <= heights[right]:
            left += 1
        else:
            right -= 1
    return best

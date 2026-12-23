"""Sliding window pattern.

When to use it
--------------
Use a sliding window for problems about a *contiguous* subarray or
substring: longest / shortest / maximum-sum segment satisfying some
condition. Instead of recomputing every segment from scratch, keep a
window ``[left, right]`` and update a running state (sum, character
counts, ...) as ``right`` expands and ``left`` shrinks.

Classic clues: "contiguous subarray", "substring", "at most K",
"longest ... without repeating", "minimum length ... at least".
"""

from __future__ import annotations


def longest_substring_without_repeating(text: str) -> int:
    """Return the length of the longest substring with no repeated char.

    Idea: remember the last index where each character was seen. When
    a character repeats inside the current window, jump ``left`` to
    just past its previous occurrence.

    Time: O(n). Space: O(min(n, alphabet size)).
    """
    last_seen: dict[str, int] = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def min_subarray_len(target: int, numbers: list[int]) -> int:
    """Return the shortest subarray length whose sum is >= ``target``.

    Assumes all numbers are positive (that is what makes shrinking
    from the left safe). Returns 0 if no subarray reaches the target.

    Idea: expand ``right`` until the window sum is big enough, then
    shrink ``left`` as far as possible while it stays big enough,
    recording the length each time.

    Time: O(n) -- each index enters and leaves the window once.
    Space: O(1).
    """
    if target <= 0:
        return 0
    left = 0
    window_sum = 0
    best: int | None = None
    for right, value in enumerate(numbers):
        window_sum += value
        while window_sum >= target:
            length = right - left + 1
            best = length if best is None else min(best, length)
            window_sum -= numbers[left]
            left += 1
    return best if best is not None else 0


def max_sum_subarray_k(numbers: list[int], k: int) -> int | None:
    """Return the maximum sum of any contiguous subarray of length ``k``.

    This is the fixed-size version of the pattern: slide a window of
    exactly ``k`` elements, adding the element that enters and
    subtracting the one that leaves. Returns ``None`` when ``k`` is
    not a valid window size for the list.

    Time: O(n). Space: O(1).
    """
    if k <= 0 or k > len(numbers):
        return None
    window_sum = sum(numbers[:k])
    best = window_sum
    for right in range(k, len(numbers)):
        window_sum += numbers[right] - numbers[right - k]
        best = max(best, window_sum)
    return best

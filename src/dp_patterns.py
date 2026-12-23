"""Dynamic programming patterns.

When to use it
--------------
DP fits problems where the answer is built from answers to smaller
versions of the same problem (optimal substructure) and those smaller
problems repeat (overlapping subproblems). Instead of recomputing
them exponentially many times, solve each subproblem once and reuse
it -- either top-down with memoisation or bottom-up with a table.

The three shapes covered here show up again and again:
1. 1D DP        -- dp[i] depends on a few previous positions.
2. Knapsack / LCS -- dp over items x capacity, or over two strings.
3. Grid DP      -- dp[r][c] depends on the cells above / left.

Classic clues: "number of ways", "maximum profit / minimum cost",
"can we reach / make ...", choices that affect later choices.
"""

from __future__ import annotations


def house_robber(numbers: list[int]) -> int:
    """Maximum sum picking non-adjacent values (1D DP).

    At each house: either rob it (its value + best up to two houses
    ago) or skip it (best up to the previous house). Only the last
    two answers are needed, so the table collapses to two variables.
    An empty list returns 0; negative values are simply skipped.

    Time: O(n). Space: O(1).
    """
    prev_two = 0  # best up to i - 2
    prev_one = 0  # best up to i - 1
    for value in numbers:
        current = max(prev_one, prev_two + value)
        prev_two, prev_one = prev_one, current
    return prev_one


def climb_stairs(n: int) -> int:
    """Number of ways to climb ``n`` stairs taking 1 or 2 steps (1D DP).

    ways(n) = ways(n - 1) + ways(n - 2): the last move was either a
    single step or a double step. ``n <= 0`` returns 0.

    Time: O(n). Space: O(1).
    """
    if n <= 0:
        return 0
    if n <= 2:
        return n
    prev_two, prev_one = 1, 2
    for _ in range(3, n + 1):
        prev_two, prev_one = prev_one, prev_two + prev_one
    return prev_one


def knapsack_01(
    weights: list[int], values: list[int], capacity: int
) -> int:
    """Maximum value fitting in ``capacity``, each item taken at most once.

    dp[c] = best value achievable with capacity c using the items
    considered so far. Iterating capacity *backwards* for each item
    is what stops the same item being taken twice in one round.

    Assumes non-negative weights/values and matching list lengths.
    A non-positive capacity or no items returns 0.

    Time: O(n * capacity). Space: O(capacity).
    """
    if capacity <= 0 or not weights:
        return 0
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


def longest_common_subsequence(text_a: str, text_b: str) -> int:
    """Length of the longest subsequence common to both strings.

    dp[i][j] covers the first i characters of ``text_a`` and first j
    of ``text_b``. Matching characters extend the diagonal answer by
    one; otherwise we take the better of dropping a character from
    either string. Only two rows are kept at a time.

    Time: O(len(a) * len(b)). Space: O(len(b)).
    """
    if not text_a or not text_b:
        return 0
    # Keep the shorter string as columns to save memory.
    if len(text_b) > len(text_a):
        text_a, text_b = text_b, text_a
    prev = [0] * (len(text_b) + 1)
    for char_a in text_a:
        current = [0] * (len(text_b) + 1)
        for j, char_b in enumerate(text_b, start=1):
            if char_a == char_b:
                current[j] = prev[j - 1] + 1
            else:
                current[j] = max(prev[j], current[j - 1])
        prev = current
    return prev[len(text_b)]


def unique_paths(rows: int, cols: int) -> int:
    """Number of paths from top-left to bottom-right of a grid (grid DP).

    Moves allowed: only right or down. Each cell's path count is the
    sum of the counts from above and from the left. One row of the
    table is enough. Non-positive dimensions return 0.

    Time: O(rows * cols). Space: O(cols).
    """
    if rows <= 0 or cols <= 0:
        return 0
    dp = [1] * cols
    for _ in range(1, rows):
        for c in range(1, cols):
            dp[c] += dp[c - 1]
    return dp[cols - 1]


def min_path_sum(grid: list[list[int]]) -> int:
    """Minimum sum path from top-left to bottom-right (grid DP).

    Moves allowed: only right or down. dp[c] holds the cheapest cost
    of reaching the current row's column c; it combines the cost from
    above (previous row, same column) and from the left (this row,
    previous column). An empty grid returns 0.

    Time: O(rows * cols). Space: O(cols).
    """
    if not grid or not grid[0]:
        return 0
    cols = len(grid[0])
    dp = [0] * cols
    dp[0] = grid[0][0]
    for c in range(1, cols):
        dp[c] = dp[c - 1] + grid[0][c]
    for r in range(1, len(grid)):
        dp[0] += grid[r][0]
        for c in range(1, cols):
            dp[c] = min(dp[c], dp[c - 1]) + grid[r][c]
    return dp[cols - 1]

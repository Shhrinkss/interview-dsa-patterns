"""Backtracking pattern.

When to use it
--------------
Backtracking builds a solution step by step and undoes ("backtracks")
a choice as soon as it cannot lead anywhere useful. It is the
standard approach when the problem asks for *all* combinations,
permutations, subsets or arrangements, or for any arrangement
satisfying constraints (N-Queens, Sudoku, word search).

The recipe is always the same: choose -> explore -> un-choose, with
a base case that records a finished solution and pruning that skips
branches which cannot work.

Classic clues: "all subsets / permutations / combinations",
"generate all valid ...", "place N queens", small input sizes
(n <= ~15) hinting at exponential search.
"""

from __future__ import annotations


def subsets(numbers: list[int]) -> list[list[int]]:
    """Return all subsets (the power set) of ``numbers``.

    At each index there are two choices: take the element or skip it.
    The empty list has one subset: the empty subset.

    Time: O(n * 2^n) -- 2^n subsets, each up to n long to copy.
    Space: O(n) for the recursion path, plus the output.
    """
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(index: int) -> None:
        if index == len(numbers):
            result.append(current[:])
            return
        current.append(numbers[index])  # choose
        backtrack(index + 1)            # explore
        current.pop()                   # un-choose
        backtrack(index + 1)            # explore without it

    backtrack(0)
    return result


def permutations(numbers: list[int]) -> list[list[int]]:
    """Return all permutations of ``numbers`` (assumed distinct).

    Builds the answer one position at a time, trying every unused
    element in the next slot.

    Time: O(n * n!). Space: O(n) for the path, plus the output.
    """
    result: list[list[int]] = []
    current: list[int] = []
    used = [False] * len(numbers)

    def backtrack() -> None:
        if len(current) == len(numbers):
            result.append(current[:])
            return
        for i, value in enumerate(numbers):
            if used[i]:
                continue
            used[i] = True
            current.append(value)
            backtrack()
            current.pop()
            used[i] = False

    backtrack()
    return result


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Return combinations of ``candidates`` that sum to ``target``.

    Each candidate may be reused unlimited times, and combinations
    that differ only in order count once. Candidates are assumed
    positive and distinct. A non-positive target returns ``[]``
    (except that this module does not treat target 0 as the empty
    combination, to keep the contract simple).

    Pruning: sorting first lets the search stop as soon as a
    candidate overshoots the remaining sum.

    Time: exponential in the worst case, roughly O(2^(target/min)).
    Space: O(target/min) for the path, plus the output.
    """
    if target <= 0:
        return []
    ordered = sorted(candidates)
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(current[:])
            return
        for i in range(start, len(ordered)):
            value = ordered[i]
            if value > remaining:
                break  # sorted: nothing later will fit either
            current.append(value)
            # Pass i (not i + 1): the same candidate may be reused.
            backtrack(i, remaining - value)
            current.pop()

    backtrack(0, target)
    return result


def generate_parentheses(n: int) -> list[str]:
    """Return all well-formed strings of ``n`` pairs of parentheses.

    Pruning is the whole trick: never add ``)`` unless an unmatched
    ``(`` is waiting, and never add more than ``n`` opening brackets.
    ``n <= 0`` returns an empty list.

    Time: O(4^n / sqrt(n)) -- the Catalan number of results.
    Space: O(n) for the path, plus the output.
    """
    if n <= 0:
        return []
    result: list[str] = []
    current: list[str] = []

    def backtrack(opened: int, closed: int) -> None:
        if len(current) == 2 * n:
            result.append("".join(current))
            return
        if opened < n:
            current.append("(")
            backtrack(opened + 1, closed)
            current.pop()
        if closed < opened:
            current.append(")")
            backtrack(opened, closed + 1)
            current.pop()

    backtrack(0, 0)
    return result

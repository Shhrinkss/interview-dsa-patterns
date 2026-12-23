import pytest

from src.dp_patterns import (
    climb_stairs,
    house_robber,
    knapsack_01,
    longest_common_subsequence,
    min_path_sum,
    unique_paths,
)


def test_house_robber():
    assert house_robber([1, 2, 3, 1]) == 4
    assert house_robber([2, 7, 9, 3, 1]) == 12
    assert house_robber([]) == 0
    assert house_robber([5]) == 5
    assert house_robber([-1, -2]) == 0


def test_climb_stairs():
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(0) == 0


def test_knapsack_01():
    assert knapsack_01([1, 3, 4], [15, 20, 30], 4) == 35
    assert knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 5) == 7
    assert knapsack_01([], [], 10) == 0
    assert knapsack_01([5], [10], 4) == 0
    assert knapsack_01([1], [10], 0) == 0


def test_knapsack_mismatched_lengths():
    with pytest.raises(ValueError):
        knapsack_01([1, 2], [10], 5)


def test_longest_common_subsequence():
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0
    assert longest_common_subsequence("", "abc") == 0
    assert longest_common_subsequence("bsbininm", "jmjkbkjkv") == 1


def test_unique_paths():
    assert unique_paths(3, 7) == 28
    assert unique_paths(3, 2) == 3
    assert unique_paths(1, 1) == 1
    assert unique_paths(0, 5) == 0
    assert unique_paths(5, 0) == 0


def test_min_path_sum():
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert min_path_sum([[1, 2], [3, 4]]) == 7
    assert min_path_sum([[5]]) == 5
    assert min_path_sum([]) == 0

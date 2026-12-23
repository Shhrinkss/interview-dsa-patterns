import pytest

from src.binary_search_answer import (
    min_eating_speed,
    ship_within_days,
    split_array_largest_sum,
)


def test_min_eating_speed():
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    assert min_eating_speed([1], 1) == 1
    assert min_eating_speed([], 5) == 0


def test_min_eating_speed_invalid_hours():
    with pytest.raises(ValueError):
        min_eating_speed([1, 2], 0)


def test_ship_within_days():
    assert ship_within_days(list(range(1, 11)), 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6
    assert ship_within_days([1, 2, 3, 1, 1], 4) == 3
    assert ship_within_days([10], 1) == 10
    assert ship_within_days([], 3) == 0


def test_ship_within_days_invalid():
    with pytest.raises(ValueError):
        ship_within_days([1], 0)


def test_split_array_largest_sum():
    assert split_array_largest_sum([7, 2, 5, 10, 8], 2) == 18
    assert split_array_largest_sum([1, 2, 3, 4, 5], 2) == 9
    assert split_array_largest_sum([1, 4, 4], 3) == 4
    assert split_array_largest_sum([5], 1) == 5
    assert split_array_largest_sum([], 1) == 0


def test_split_array_invalid_k():
    with pytest.raises(ValueError):
        split_array_largest_sum([1, 2], 3)
    with pytest.raises(ValueError):
        split_array_largest_sum([1, 2], 0)

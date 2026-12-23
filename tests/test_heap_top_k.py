import pytest

from src.heap_top_k import k_closest_points, kth_largest, top_k_frequent


def test_kth_largest():
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([1], 1) == 1
    assert kth_largest([-1, -5, 0], 3) == -5


def test_kth_largest_invalid():
    with pytest.raises(ValueError):
        kth_largest([1, 2], 0)
    with pytest.raises(ValueError):
        kth_largest([1, 2], 3)
    with pytest.raises(ValueError):
        kth_largest([], 1)


def test_top_k_frequent():
    assert top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert top_k_frequent([1, 1, 2, 2], 2) == [1, 2]  # tie: smaller first
    assert top_k_frequent([1, 2], 5) == [1, 2]
    assert top_k_frequent([1, 2], 0) == []
    assert top_k_frequent([], 2) == []


def test_k_closest_points():
    assert k_closest_points([(1, 3), (-2, 2)], 1) == [(-2, 2)]
    assert k_closest_points([(3, 3), (5, -1), (-2, 4)], 2) == [(3, 3), (-2, 4)]
    assert k_closest_points([(0, 0)], 5) == [(0, 0)]
    assert k_closest_points([(1, 1)], 0) == []
    assert k_closest_points([], 2) == []

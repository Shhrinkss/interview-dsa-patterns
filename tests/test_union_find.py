import pytest

from src.union_find import UnionFind, count_components, find_redundant_connection


def test_union_find_basics():
    uf = UnionFind(5)
    assert uf.components == 5
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False  # already connected
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert uf.components == 3


def test_union_find_empty_and_invalid():
    assert UnionFind(0).components == 0
    with pytest.raises(ValueError):
        UnionFind(-1)


def test_count_components():
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    assert count_components(5, [(0, 1), (1, 2), (2, 3), (3, 4)]) == 1
    assert count_components(3, []) == 3
    assert count_components(0, []) == 0
    assert count_components(2, [(0, 1), (0, 1)]) == 1  # duplicate edge


def test_find_redundant_connection():
    assert find_redundant_connection([(1, 2), (1, 3), (2, 3)]) == (2, 3)
    assert find_redundant_connection(
        [(1, 2), (2, 3), (3, 4), (1, 4), (1, 5)]
    ) == (1, 4)
    assert find_redundant_connection([(0, 1), (1, 2)]) is None
    assert find_redundant_connection([]) is None

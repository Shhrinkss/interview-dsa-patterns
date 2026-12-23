from src.grid_traversal import (
    flood_fill,
    num_islands,
    shortest_path_binary_matrix,
)


def test_num_islands():
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]
    assert num_islands(grid) == 1
    grid2 = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(grid2) == 3
    assert num_islands([]) == 0
    assert num_islands([["0"]]) == 0
    assert num_islands([["1"]]) == 1


def test_num_islands_does_not_mutate():
    grid = [["1", "0"], ["0", "1"]]
    num_islands(grid)
    assert grid == [["1", "0"], ["0", "1"]]


def test_flood_fill():
    image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    assert flood_fill(image, 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
    assert image == [[1, 1, 1], [1, 1, 0], [1, 0, 1]]  # input untouched


def test_flood_fill_edge_cases():
    assert flood_fill([[0, 0], [0, 0]], 0, 0, 0) == [[0, 0], [0, 0]]
    assert flood_fill([], 0, 0, 1) == []
    assert flood_fill([[1]], 5, 5, 2) == [[1]]


def test_shortest_path_binary_matrix():
    assert shortest_path_binary_matrix([[0, 1], [1, 0]]) == 2
    assert shortest_path_binary_matrix(
        [[0, 0, 0], [1, 1, 0], [1, 1, 0]]
    ) == 4
    assert shortest_path_binary_matrix([[0]]) == 1


def test_shortest_path_no_path():
    assert shortest_path_binary_matrix([[1, 0], [0, 0]]) == -1
    assert shortest_path_binary_matrix([[0, 1], [1, 1]]) == -1
    assert shortest_path_binary_matrix([]) == -1

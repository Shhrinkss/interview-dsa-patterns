from src.backtracking import (
    combination_sum,
    generate_parentheses,
    permutations,
    subsets,
)


def test_subsets():
    result = subsets([1, 2, 3])
    assert len(result) == 8
    assert [] in result
    assert [1, 2, 3] in result
    assert sorted(map(sorted, result)) == sorted(
        [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
    )
    assert subsets([]) == [[]]


def test_permutations():
    result = permutations([1, 2, 3])
    assert len(result) == 6
    assert [1, 2, 3] in result
    assert [3, 2, 1] in result
    assert len({tuple(p) for p in result}) == 6  # all distinct
    assert permutations([1]) == [[1]]
    assert permutations([]) == [[]]


def test_combination_sum():
    assert sorted(combination_sum([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]
    assert sorted(combination_sum([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert combination_sum([2], 1) == []
    assert combination_sum([2, 3], 0) == []
    assert combination_sum([], 5) == []


def test_generate_parentheses():
    assert generate_parentheses(1) == ["()"]
    assert sorted(generate_parentheses(3)) == sorted(
        ["((()))", "(()())", "(())()", "()(())", "()()()"]
    )
    assert generate_parentheses(0) == []
    assert generate_parentheses(-1) == []

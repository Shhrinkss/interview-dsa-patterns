from src.sliding_window import (
    longest_substring_without_repeating,
    max_sum_subarray_k,
    min_subarray_len,
)


def test_longest_substring():
    assert longest_substring_without_repeating("abcabcbb") == 3
    assert longest_substring_without_repeating("bbbbb") == 1
    assert longest_substring_without_repeating("pwwkew") == 3
    assert longest_substring_without_repeating("") == 0
    assert longest_substring_without_repeating("abcdef") == 6
    assert longest_substring_without_repeating("abba") == 2


def test_min_subarray_len():
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(4, [1, 4, 4]) == 1
    assert min_subarray_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert min_subarray_len(5, []) == 0
    assert min_subarray_len(0, [1, 2]) == 0


def test_max_sum_subarray_k():
    assert max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_sum_subarray_k([-1, -2, -3], 2) == -3
    assert max_sum_subarray_k([1, 2, 3], 3) == 6
    assert max_sum_subarray_k([1, 2], 5) is None
    assert max_sum_subarray_k([1, 2], 0) is None
    assert max_sum_subarray_k([], 1) is None

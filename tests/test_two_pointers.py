from src.two_pointers import is_palindrome, max_water_container, two_sum_sorted


def test_two_sum_sorted_found():
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([1, 2, 3, 4, 6], 6) == (1, 3)


def test_two_sum_sorted_not_found():
    assert two_sum_sorted([1, 2, 3], 100) is None
    assert two_sum_sorted([], 0) is None
    assert two_sum_sorted([5], 5) is None


def test_two_sum_sorted_negatives():
    assert two_sum_sorted([-3, 0, 3, 4], 0) == (0, 2)


def test_is_palindrome():
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("")
    assert is_palindrome("!!!")
    assert is_palindrome("a")
    assert not is_palindrome("hello")
    assert not is_palindrome("ab")


def test_max_water_container():
    assert max_water_container([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_water_container([1, 1]) == 1
    assert max_water_container([]) == 0
    assert max_water_container([5]) == 0
    assert max_water_container([0, 0]) == 0

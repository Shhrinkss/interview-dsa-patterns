from src.fast_slow_pointers import (
    build_list,
    find_cycle_start,
    find_middle,
    has_cycle,
    to_list,
)


def make_cycle(values, cycle_index):
    head = build_list(values)
    nodes = []
    node = head
    while node is not None:
        nodes.append(node)
        node = node.next
    nodes[-1].next = nodes[cycle_index]
    return head, nodes


def test_build_and_to_list():
    assert to_list(build_list([1, 2, 3])) == [1, 2, 3]
    assert build_list([]) is None
    assert to_list(None) == []


def test_has_cycle_false():
    assert not has_cycle(build_list([1, 2, 3, 4]))
    assert not has_cycle(None)
    assert not has_cycle(build_list([1]))


def test_has_cycle_true():
    head, _ = make_cycle([3, 2, 0, -4], 1)
    assert has_cycle(head)
    head, _ = make_cycle([1], 0)
    assert has_cycle(head)


def test_find_middle():
    assert find_middle(build_list([1, 2, 3, 4, 5])).val == 3
    assert find_middle(build_list([1, 2, 3, 4])).val == 3  # second middle
    assert find_middle(build_list([1])).val == 1
    assert find_middle(None) is None


def test_find_cycle_start():
    head, nodes = make_cycle([3, 2, 0, -4], 1)
    assert find_cycle_start(head) is nodes[1]
    head, nodes = make_cycle([1, 2], 0)
    assert find_cycle_start(head) is nodes[0]
    head, nodes = make_cycle([1], 0)
    assert find_cycle_start(head) is nodes[0]


def test_find_cycle_start_acyclic():
    assert find_cycle_start(build_list([1, 2, 3])) is None
    assert find_cycle_start(None) is None

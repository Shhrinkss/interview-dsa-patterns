"""Fast / slow pointers (Floyd's tortoise and hare) pattern.

When to use it
--------------
Use two pointers moving at different speeds through a linked list (or
anything you can step through like one). The slow pointer moves one
step at a time, the fast pointer two. If there is a cycle they must
eventually meet; when the fast pointer reaches the end, the slow one
is sitting in the middle. Both tricks work in O(1) extra space, with
no visited-set needed.

Classic clues: "linked list cycle", "middle of the linked list",
"find where the cycle begins", "happy number".
"""

from __future__ import annotations


class ListNode:
    """A minimal singly linked list node."""

    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val = val
        self.next = next

    def __repr__(self) -> str:  # pragma: no cover - debugging helper
        return f"ListNode({self.val})"


def build_list(values: list[int]) -> ListNode | None:
    """Build a linked list from ``values`` and return its head.

    Small helper so tests and examples do not repeat the same wiring.

    Time: O(n). Space: O(n) for the nodes themselves.
    """
    head: ListNode | None = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    """Return the values of an acyclic list as a Python list.

    Time: O(n). Space: O(n).
    """
    values: list[int] = []
    node = head
    while node is not None:
        values.append(node.val)
        node = node.next
    return values


def has_cycle(head: ListNode | None) -> bool:
    """Return True if the linked list contains a cycle.

    Idea: the fast pointer gains one step on the slow pointer per
    round, so inside a cycle it cannot jump over it forever -- they
    meet. If the fast pointer falls off the end, there is no cycle.

    Time: O(n). Space: O(1).
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def find_middle(head: ListNode | None) -> ListNode | None:
    """Return the middle node of the list (second middle if even length).

    For ``1 -> 2 -> 3 -> 4`` this returns the node with value 3.
    Returns ``None`` for an empty list. Assumes the list has no cycle.

    Time: O(n). Space: O(1).
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next
    return slow


def find_cycle_start(head: ListNode | None) -> ListNode | None:
    """Return the node where the cycle begins, or ``None`` if acyclic.

    Idea: first find a meeting point inside the cycle with fast/slow
    pointers. Then restart one pointer at the head and move both one
    step at a time -- the maths works out so they meet exactly at the
    first node of the cycle.

    Time: O(n). Space: O(1).
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None
    if slow is not fast:
        return None
    walker = head
    while walker is not slow:
        walker = walker.next  # type: ignore[union-attr]
        slow = slow.next  # type: ignore[union-attr]
    return walker

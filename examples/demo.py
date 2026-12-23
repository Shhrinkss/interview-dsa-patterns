"""Runnable demo: one small example per pattern.

Run from the project root:

    python examples/demo.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.backtracking import combination_sum, generate_parentheses
from src.binary_search_answer import min_eating_speed, ship_within_days
from src.dp_patterns import house_robber, knapsack_01, longest_common_subsequence
from src.fast_slow_pointers import build_list, find_middle, has_cycle
from src.grid_traversal import num_islands, shortest_path_binary_matrix
from src.heap_top_k import kth_largest, top_k_frequent
from src.sliding_window import longest_substring_without_repeating, min_subarray_len
from src.trie import Trie
from src.two_pointers import is_palindrome, max_water_container, two_sum_sorted
from src.union_find import count_components, find_redundant_connection


def main() -> None:
    print("Interview DSA Patterns -- demo")
    print("-" * 40)

    print("Two pointers")
    print("  two_sum_sorted([2, 7, 11, 15], 9) =", two_sum_sorted([2, 7, 11, 15], 9))
    print("  is_palindrome('A man, a plan, a canal: Panama') =",
          is_palindrome("A man, a plan, a canal: Panama"))
    print("  max_water_container([1, 8, 6, 2, 5, 4, 8, 3, 7]) =",
          max_water_container([1, 8, 6, 2, 5, 4, 8, 3, 7]))

    print("Sliding window")
    print("  longest_substring_without_repeating('abcabcbb') =",
          longest_substring_without_repeating("abcabcbb"))
    print("  min_subarray_len(7, [2, 3, 1, 2, 4, 3]) =",
          min_subarray_len(7, [2, 3, 1, 2, 4, 3]))

    print("Fast / slow pointers")
    head = build_list([1, 2, 3, 4, 5])
    print("  middle of 1->2->3->4->5 =", find_middle(head).val)
    print("  has_cycle(1->2->3->4->5) =", has_cycle(head))

    print("Binary search on the answer")
    print("  min_eating_speed([3, 6, 7, 11], 8) =", min_eating_speed([3, 6, 7, 11], 8))
    print("  ship_within_days([1..10], 5) =",
          ship_within_days(list(range(1, 11)), 5))

    print("BFS / DFS on a grid")
    grid = [["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]
    print("  num_islands(example grid) =", num_islands(grid))
    print("  shortest_path_binary_matrix([[0,1],[1,0]]) =",
          shortest_path_binary_matrix([[0, 1], [1, 0]]))

    print("Heap top-K")
    print("  kth_largest([3, 2, 1, 5, 6, 4], 2) =", kth_largest([3, 2, 1, 5, 6, 4], 2))
    print("  top_k_frequent([1, 1, 1, 2, 2, 3], 2) =",
          top_k_frequent([1, 1, 1, 2, 2, 3], 2))

    print("Union-Find")
    print("  count_components(5, [(0,1),(1,2),(3,4)]) =",
          count_components(5, [(0, 1), (1, 2), (3, 4)]))
    print("  find_redundant_connection([(1,2),(1,3),(2,3)]) =",
          find_redundant_connection([(1, 2), (1, 3), (2, 3)]))

    print("Trie")
    trie = Trie()
    for word in ["apple", "app", "application", "banana"]:
        trie.insert(word)
    print("  search('app') =", trie.search("app"),
          "| starts_with('appl') =", trie.starts_with("appl"))
    print("  autocomplete('app') =", trie.autocomplete("app"))

    print("Backtracking")
    print("  combination_sum([2, 3, 6, 7], 7) =", combination_sum([2, 3, 6, 7], 7))
    print("  generate_parentheses(3) =", generate_parentheses(3))

    print("DP patterns")
    print("  house_robber([2, 7, 9, 3, 1]) =", house_robber([2, 7, 9, 3, 1]))
    print("  knapsack_01([1, 3, 4], [15, 20, 30], 4) =",
          knapsack_01([1, 3, 4], [15, 20, 30], 4))
    print("  longest_common_subsequence('abcde', 'ace') =",
          longest_common_subsequence("abcde", "ace"))


if __name__ == "__main__":
    main()

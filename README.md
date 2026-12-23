# Interview DSA Patterns

Classic data-structures-and-algorithms interview patterns, implemented
from scratch in Python — one module per pattern, with an explanation of
when to use it, two or three classic problems solved with it, the
time/space complexity, and tests.

## Why I made this

Hi, I'm Rinku, a second-year BCA student at Avantika University, Ujjain.
I'm preparing for technical interviews, and I kept noticing that most
interview questions are not completely new problems — they are the same
handful of patterns wearing different stories. A "minimum ship capacity"
question and a "minimum eating speed" question look unrelated until you
see that both are binary search on the answer.

So instead of only solving problems one by one, I built this project to
learn the patterns themselves: what clue in a problem points to a
pattern, how the pattern works, and how to explain it out loud. Writing
each one from scratch (no libraries beyond the Python standard library)
and testing the edge cases is how I'm making sure I actually understand
them, not just recognise them.

## Patterns covered

| Pattern | When to use it | Example problems in this repo | Typical complexity |
|---|---|---|---|
| Two pointers | Sorted array, pair/triplet search, comparing from both ends | Two Sum (sorted), Valid Palindrome, Container With Most Water | O(n) time, O(1) space |
| Sliding window | Contiguous subarray/substring with a condition | Longest Substring Without Repeating Characters, Minimum Size Subarray Sum, Max Sum Subarray of Size K | O(n) time, O(1)–O(n) space |
| Fast / slow pointers | Linked-list cycle or middle, in O(1) extra space | Linked List Cycle, Middle of the Linked List, Cycle Start | O(n) time, O(1) space |
| Binary search on the answer | "Minimum X such that ..." where feasibility is monotonic | Koko Eating Bananas, Capacity to Ship Packages, Split Array Largest Sum | O(n log range) time, O(1) space |
| BFS / DFS on a grid | Connected regions (DFS) or shortest path in an unweighted grid (BFS) | Number of Islands, Flood Fill, Shortest Path in Binary Matrix | O(rows × cols) time and space |
| Heap top-K | K largest / smallest / most frequent without sorting everything | Kth Largest Element, Top K Frequent Elements, K Closest Points | O(n log K) time, O(K) space |
| Union-Find | Connectivity while groups keep merging | Number of Connected Components, Redundant Connection | Almost O(1) per operation |
| Trie | Prefix questions, autocomplete, dictionary lookups | Insert/Search/StartsWith, Autocomplete, Longest Common Prefix | O(word length) per operation |
| Backtracking | All combinations/permutations/arrangements, constraint search | Subsets, Permutations, Combination Sum, Generate Parentheses | Exponential (output-sized) |
| DP patterns | Optimal substructure + overlapping subproblems: 1D DP, knapsack/LCS, grid DP | House Robber, Climbing Stairs, 0/1 Knapsack, Longest Common Subsequence, Unique Paths, Minimum Path Sum | Varies: O(n) to O(n × capacity) |

Each module in `src/` starts with a docstring explaining when to reach
for that pattern and the clues that give it away, and every function
documents its own time and space complexity.

## Setup

The implementation code uses only the Python standard library, so there
is nothing to install to read or run it. You only need `pytest` for the
tests:

```bash
git clone <this-repo-url>
cd interview-dsa-patterns
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Python 3.10 or newer is recommended (the code uses modern type hints
like `list[int]`).

## Usage

Run the demo — one small example per pattern:

```bash
python examples/demo.py
```

Run the tests:

```bash
python -m pytest -q
```

Or import a pattern directly:

```python
from src.sliding_window import longest_substring_without_repeating
from src.heap_top_k import top_k_frequent

print(longest_substring_without_repeating("abcabcbb"))  # 3
print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))            # [1, 2]
```

## Project structure

```text
interview-dsa-patterns/
├── README.md
├── LICENSE
├── requirements.txt          # pytest only; implementation is stdlib-only
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── two_pointers.py
│   ├── sliding_window.py
│   ├── fast_slow_pointers.py
│   ├── binary_search_answer.py
│   ├── grid_traversal.py
│   ├── heap_top_k.py
│   ├── union_find.py
│   ├── trie.py
│   ├── backtracking.py
│   └── dp_patterns.py
├── tests/                    # one test file per pattern
│   ├── conftest.py
│   ├── test_two_pointers.py
│   ├── test_sliding_window.py
│   ├── test_fast_slow_pointers.py
│   ├── test_binary_search_answer.py
│   ├── test_grid_traversal.py
│   ├── test_heap_top_k.py
│   ├── test_union_find.py
│   ├── test_trie.py
│   ├── test_backtracking.py
│   └── test_dp_patterns.py
└── examples/
    └── demo.py               # runnable demo, one example per pattern
```

## Interview talking points

Notes I use to practise explaining my thinking out loud, not just
writing code:

**Recognising the pattern from the clues**

- "Sorted array" + "pair that sums to…" → two pointers; sorting first
  (O(n log n)) is often worth it to unlock the O(n) scan.
- "Contiguous subarray/substring", "longest/shortest … satisfying…" →
  sliding window. If the window condition breaks when values can be
  negative, say so — that is when prefix sums take over.
- "Linked list", "cycle", "middle", "O(1) extra space" → fast/slow
  pointers instead of a visited set.
- "Minimum speed/capacity/days so that…" → binary search on the answer.
  The sentence to say: *"If x works, every larger x works too, so the
  feasible answers form a suffix — I can binary search the boundary."*
- Grid + "regions/islands" → DFS; grid + "shortest/fewest steps" → BFS,
  because BFS expands level by level in an unweighted graph.
- "K largest / most frequent / closest" → a size-K heap, especially if
  K is small or the data streams in.
- "Connected components", edges arriving one by one, "redundant edge" →
  Union-Find.
- "Prefix", "autocomplete", "dictionary" → trie; a hash set only
  answers exact matches.
- "All subsets/permutations/combinations", small n → backtracking:
  choose, explore, un-choose, and prune early.
- "Number of ways", "max profit / min cost", choices affecting later
  choices → DP. Name the state out loud: *"dp[i] means the best answer
  considering the first i items."*

**Brute force → optimise narration**

1. Start with the brute force and its complexity, even if it's slow.
   It shows you understand the problem and gives you a baseline to
   improve: *"Checking every pair is O(n²); the array is sorted, so…"*
2. Name the wasted work: recomputing window sums, re-checking pairs
   that can't work, re-solving the same subproblem. The pattern is
   usually just the tool that removes that specific waste.
3. State the invariant that makes the optimisation correct — e.g. why
   moving the shorter container wall is safe, or why shrinking the
   window from the left never skips a valid answer.
4. Give the new time/space complexity and compare it with the brute
   force, including any trade-off (extra space for a heap, sorting
   cost, recursion depth).
5. Walk through one small example and the edge cases before coding:
   empty input, single element, duplicates, no valid answer. Most of
   the tests in this repo come from exactly those cases.

## Author

**Rinku Kumawat** — second-year BCA student, Avantika University, Ujjain.

Built as part of my interview preparation. Feedback and corrections are
welcome — explaining these patterns clearly is part of what I'm
practising.

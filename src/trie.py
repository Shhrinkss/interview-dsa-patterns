"""Trie (prefix tree) pattern.

When to use it
--------------
A trie stores words character by character in a tree, so all words
sharing a prefix share the same path. That makes prefix questions --
"does any word start with ...?", "autocomplete this", "longest
common prefix" -- cost time proportional to the prefix length, not
to the number of stored words. A hash set can answer exact-match
lookups, but it cannot answer prefix questions without scanning.

Classic clues: "prefix", "autocomplete", "dictionary / word search
with wildcards", "longest word that can be built letter by letter".
"""

from __future__ import annotations


class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end = False


class Trie:
    """A set of words supporting insert, exact search and prefix search."""

    def __init__(self) -> None:
        self._root = _TrieNode()
        self._word_count = 0

    def insert(self, word: str) -> None:
        """Add ``word`` to the trie. Inserting twice changes nothing.

        Time: O(len(word)). Space: O(len(word)) worst case.
        """
        node = self._root
        for char in word:
            node = node.children.setdefault(char, _TrieNode())
        if not node.is_end:
            node.is_end = True
            self._word_count += 1

    def _walk(self, prefix: str) -> _TrieNode | None:
        node = self._root
        for char in prefix:
            nxt = node.children.get(char)
            if nxt is None:
                return None
            node = nxt
        return node

    def search(self, word: str) -> bool:
        """Return True only if ``word`` itself was inserted.

        Time: O(len(word)). Space: O(1).
        """
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Return True if any inserted word starts with ``prefix``.

        The empty prefix always matches (every word starts with it),
        even in an empty trie.

        Time: O(len(prefix)). Space: O(1).
        """
        return self._walk(prefix) is not None

    def autocomplete(self, prefix: str, limit: int = 10) -> list[str]:
        """Return up to ``limit`` inserted words starting with ``prefix``.

        Results come back in alphabetical order. ``limit <= 0``
        returns an empty list.

        Time: O(len(prefix) + number of matching characters visited).
        Space: O(longest matching word) for the DFS path, plus output.
        """
        if limit <= 0:
            return []
        start = self._walk(prefix)
        if start is None:
            return []
        results: list[str] = []

        def dfs(node: _TrieNode, current: str) -> None:
            if len(results) >= limit:
                return
            if node.is_end:
                results.append(current)
            for char in sorted(node.children):
                dfs(node.children[char], current + char)
                if len(results) >= limit:
                    return

        dfs(start, prefix)
        return results

    def __len__(self) -> int:
        return self._word_count

    def __contains__(self, word: str) -> bool:
        return self.search(word)


def longest_common_prefix(words: list[str]) -> str:
    """Return the longest prefix shared by every word in ``words``.

    Solved with a trie: insert all words, then walk down from the
    root while there is exactly one child and no word ends -- that
    single path is the common prefix. (A plain loop over characters
    also works; the trie version shows how the structure helps.)

    Time: O(total characters). Space: O(total characters).
    """
    if not words:
        return ""
    if "" in words:
        return ""
    trie = Trie()
    for word in words:
        trie.insert(word)
    prefix_chars: list[str] = []
    node = trie._root
    while len(node.children) == 1 and not node.is_end:
        char, node = next(iter(node.children.items()))
        prefix_chars.append(char)
    return "".join(prefix_chars)

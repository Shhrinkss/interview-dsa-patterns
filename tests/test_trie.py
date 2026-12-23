from src.trie import Trie, longest_common_prefix


def make_trie():
    trie = Trie()
    for word in ["apple", "app", "application", "banana"]:
        trie.insert(word)
    return trie


def test_insert_and_search():
    trie = make_trie()
    assert trie.search("apple")
    assert trie.search("app")
    assert not trie.search("appl")  # prefix is not a word
    assert not trie.search("apples")
    assert "banana" in trie
    assert len(trie) == 4


def test_insert_duplicate():
    trie = Trie()
    trie.insert("cat")
    trie.insert("cat")
    assert len(trie) == 1


def test_starts_with():
    trie = make_trie()
    assert trie.starts_with("appl")
    assert trie.starts_with("ban")
    assert trie.starts_with("")
    assert not trie.starts_with("cat")
    assert not Trie().starts_with("a")


def test_autocomplete():
    trie = make_trie()
    assert trie.autocomplete("app") == ["app", "apple", "application"]
    assert trie.autocomplete("app", limit=2) == ["app", "apple"]
    assert trie.autocomplete("z") == []
    assert trie.autocomplete("app", limit=0) == []


def test_longest_common_prefix():
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["alone"]) == "alone"
    assert longest_common_prefix([]) == ""
    assert longest_common_prefix(["", "abc"]) == ""
    assert longest_common_prefix(["app", "apple"]) == "app"

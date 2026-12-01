import itertools
import time

import pytest

from tasks.logs import WordCounter, chunks, top_ips


def test_word_counter():
    wc = WordCounter()
    wc.add_word("apple")
    wc.add_word("banana")
    wc.add_word("apple")
    assert wc.get_count("apple") == 2
    assert wc.get_count("banana") == 1
    assert wc.get_count("cucumber") == 0


def test_word_counter_instances_are_independent():
    a = WordCounter()
    b = WordCounter()
    a.add_word("x")
    assert b.get_count("x") == 0


def test_top_ips():
    lines = [
        "10.0.0.1 GET /",
        "10.0.0.2 GET /",
        "",
        "10.0.0.1 GET /a",
        "10.0.0.3 GET /",
        "10.0.0.1 POST /b",
        "10.0.0.2 GET /c",
    ]
    assert top_ips(lines, 2) == [("10.0.0.1", 3), ("10.0.0.2", 2)]


def test_top_ips_empty():
    assert top_ips([], 3) == []


@pytest.mark.parametrize("items, size, expected", [
    pytest.param([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]], id="with_tail"),
    pytest.param([1, 2, 3, 4], 2, [[1, 2], [3, 4]], id="no_empty_tail"),
    pytest.param([], 3, [], id="empty"),
    pytest.param([1, 2], 5, [[1, 2]], id="size_bigger_than_list"),
])
def test_chunks(items, size, expected):
    assert list(chunks(items, size)) == expected


def test_chunks_is_generator():
    gen = chunks([1, 2, 3], 1)
    assert next(gen) == [1]


# ---------- edge cases found in review ----------

def test_top_ips_sorted_by_count_not_by_first_appearance():
    lines = ["10.0.0.9 GET /", "10.0.0.1 GET /", "10.0.0.1 GET /a"]
    assert top_ips(lines, 1) == [("10.0.0.1", 2)]


def test_top_ips_no_duplicates():
    lines = ["10.0.0.1 GET /", "10.0.0.1 GET /", "10.0.0.2 GET /"]
    assert top_ips(lines, 2) == [("10.0.0.1", 2), ("10.0.0.2", 1)]


def test_top_ips_tie_is_sorted_by_ip():
    """Same count: smaller IP string first, so the result is stable."""
    lines = ["10.0.0.3 GET /", "10.0.0.1 GET /", "10.0.0.2 GET /"]
    assert top_ips(lines, 3) == [("10.0.0.1", 1), ("10.0.0.2", 1), ("10.0.0.3", 1)]


def test_top_ips_n_bigger_than_unique_ips():
    assert top_ips(["10.0.0.1 GET /"], 5) == [("10.0.0.1", 1)]


def test_top_ips_skips_whitespace_only_lines_and_handles_tabs():
    lines = ["   ", "\t", "10.0.0.1\tGET /", "10.0.0.1 GET /"]
    assert top_ips(lines, 1) == [("10.0.0.1", 2)]


def test_top_ips_large_log_is_fast():
    """30 000 unique IPs: a linear solution takes milliseconds, a quadratic one takes seconds."""
    lines = [f"10.{i // 65536}.{(i // 256) % 256}.{i % 256} GET /" for i in range(30_000)]
    start = time.perf_counter()
    top_ips(lines, 3)
    assert time.perf_counter() - start < 1


def test_chunks_does_not_change_input():
    data = [1, 2, 3, 4, 5]
    list(chunks(data, 2))
    assert data == [1, 2, 3, 4, 5]


@pytest.mark.parametrize("items, expected", [
    pytest.param((1, 2, 3), [[1, 2], [3]], id="tuple"),
    pytest.param(range(5), [[0, 1], [2, 3], [4]], id="range"),
    pytest.param((x for x in [1, 2, 3]), [[1, 2], [3]], id="generator"),
])
def test_chunks_any_iterable_gives_lists(items, expected):
    """chunks works with any iterable and always yields lists."""
    assert list(chunks(items, 2)) == expected


@pytest.mark.parametrize("size", [0, -1])
def test_chunks_invalid_size(size):
    """size < 1 must raise ValueError, not loop forever.

    islice takes at most 10 items, so a buggy endless generator
    fails this test instead of eating all memory.
    """
    with pytest.raises(ValueError):
        list(itertools.islice(chunks([1, 2, 3], size), 10))


def test_word_counter_many_words():
    wc = WordCounter()
    for _ in range(1000):
        wc.add_word("ssh")
    wc.add_word("dns")
    assert wc.get_count("ssh") == 1000
    assert wc.get_count("dns") == 1

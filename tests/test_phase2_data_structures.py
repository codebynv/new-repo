"""Unit tests for Phase 2 modules (05-Lists through 08-Dictionaries)."""

import pytest


def test_lists_and_matrices(load_mod):
    stats = load_mod("05-Lists/01_list_operations_and_stats.py")
    assert stats.safe_get([10, 20], -2) == 10
    assert stats.compute_stats([1, 2, 3, 4])["median"] == 2.5
    with pytest.raises(ValueError):
        stats.compute_stats([1.0, float("nan")])

    dedup = load_mod("05-Lists/02_comprehensions_and_deduplication.py")
    assert dedup.deduplicate_preserve_order(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
    assert dedup.rotate_right([1, 2, 3], 4) == [3, 1, 2]

    mat = load_mod("05-Lists/03_matrix_operations_and_sliding_window.py")
    assert mat.max_subarray_sum_k([4, -1, 2, 1], 2) == 3.0
    with pytest.raises(TypeError):
        mat.max_subarray_sum_k([1, 2, 3], True)
    with pytest.raises(ValueError):
        mat.multiply_matrices([[1, 2]], [[1, 2]])


def test_tuples_and_leaderboard(load_mod):
    pack = load_mod("06-Tuples/01_tuple_packing_and_unpacking.py")
    assert pack.split_record((1, 2, 3, 4)) == (1, [2, 3], 4)
    with pytest.raises(ValueError):
        pack.split_record((1,))

    geo = load_mod("06-Tuples/02_coordinate_geometry_records.py")
    assert geo.midpoint((0, 0), (4, 6)) == (2.0, 3.0)
    with pytest.raises(TypeError):
        geo.euclidean_distance((True, 0), (1, 1))

    lb = load_mod("06-Tuples/03_namedtuple_leaderboard.py")
    entries = [
        lb.PlayerScore("Zoe", 100, 30),
        lb.PlayerScore("Amy", 100, 30),
        lb.PlayerScore("Ben", 90, 20),
    ]
    ranked = lb.rank_leaderboard(entries)
    assert [(r, p.name) for r, p in ranked] == [(1, "Amy"), (1, "Zoe"), (3, "Ben")]
    with pytest.raises(ValueError):
        lb.rank_leaderboard([lb.PlayerScore("   ", 50, 10)])
    with pytest.raises(TypeError):
        lb.rank_leaderboard([lb.PlayerScore("Bob", True, 10)])


def test_sets_and_rbac(load_mod):
    basics = load_mod("07-Sets/01_set_operations_basics.py")
    diff = basics.compare_tag_sets({"a", "b"}, {"b", "c"})
    assert diff["common"] == ["b"]
    assert diff["exclusive_either"] == ["a", "c"]

    dup = load_mod("07-Sets/02_membership_and_duplicate_finder.py")
    assert dup.find_duplicates(["x", "y", "x", "z", "y"]) == ["x", "y"]
    assert dup.is_pangram("Sphinx of black quartz, judge my vow") is True

    rbac = load_mod("07-Sets/03_frozenset_and_permission_analyzer.py")
    assert rbac.jaccard_similarity(set(), set()) == 1.0
    assert rbac.audit_role_escalation(frozenset({"read"}), frozenset({"read", "write"})) == {
        "added": ["write"],
        "removed": [],
        "retained": ["read"],
    }


def test_dictionaries_and_inventory(load_mod):
    crud = load_mod("08-Dictionaries/01_dictionary_crud_and_iteration.py")
    book = {}
    crud.upsert_score(book, "Nirav", 98)
    assert crud.top_scorer(book) == ("Nirav", 98)
    with pytest.raises(TypeError):
        crud.upsert_score(book, "Nirav", True)

    freq = load_mod("08-Dictionaries/02_frequency_counter_and_grouping.py")
    assert freq.word_frequencies("One, one! Two.") == {"one": 2, "two": 1}
    with pytest.raises(KeyError):
        freq.group_by_key([{"name": "A"}], "dept")

    inv_mod = load_mod("08-Dictionaries/03_nested_inventory_and_merge.py")
    inv = {"A": {"qty": 4, "price": 10.0}}
    with pytest.raises(TypeError):
        inv_mod.adjust_stock(inv, "A", True)
    with pytest.raises(ValueError):
        inv_mod.adjust_stock(inv, "A", -5)

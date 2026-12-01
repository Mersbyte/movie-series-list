import pytest
from project import check_score, search_list, get_summary, suggest_movie


def test_check_score():
    assert check_score("8") == 8.0
    assert check_score("7.25") == 7.2
    assert check_score("10") == 10.0

    with pytest.raises(ValueError):
        check_score("0")
    with pytest.raises(ValueError):
        check_score("12")
    with pytest.raises(ValueError):
        check_score("good")


def test_search_list():
    data = [
        {"title": "Interstellar", "kind": "Movie", "genre": "Sci-Fi", "done": True, "score": 9.0},
        {"title": "Dark", "kind": "Series", "genre": "Sci-Fi", "done": True, "score": 9.5},
        {"title": "Parasite", "kind": "Movie", "genre": "Thriller", "done": False, "score": None},
    ]

    res1 = search_list(data, "sci")
    assert len(res1) == 2

    res2 = search_list(data, "parasite")
    assert len(res2) == 1
    assert res2[0]["title"] == "Parasite"

    assert search_list(data, "comedy") == []
    assert search_list(data, "   ") == []


def test_get_summary():
    data = [
        {"title": "Interstellar", "kind": "Movie", "genre": "Sci-Fi", "done": True, "score": 9.0},
        {"title": "Dark", "kind": "Series", "genre": "Sci-Fi", "done": True, "score": 9.5},
        {"title": "Parasite", "kind": "Movie", "genre": "Thriller", "done": False, "score": None},
    ]

    info = get_summary(data)
    assert info["total"] == 3
    assert info["watched"] == 2
    assert info["unwatched"] == 1
    assert info["avg"] == 9.25
    assert info["best"] == "Dark"

    empty = get_summary([])
    assert empty["total"] == 0
    assert empty["avg"] == 0.0
    assert empty["best"] is None


def test_suggest_movie():
    data = [
        {"title": "Interstellar", "kind": "Movie", "genre": "Sci-Fi", "done": True, "score": 9.0},
        {"title": "Parasite", "kind": "Movie", "genre": "Thriller", "done": False, "score": None},
    ]
    pick = suggest_movie(data)
    assert pick["title"] == "Parasite"

    all_done = [
        {"title": "Interstellar", "kind": "Movie", "genre": "Thriller", "done": True, "score": 9.0},
    ]
    assert suggest_movie(all_done) is None

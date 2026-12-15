"""Task 1 checks based on the examples on page 6."""

import csv

import pytest

import algorithms as a


# AI-assisted (ChatGPT): checks for search boundaries and stable sorting.
@pytest.mark.parametrize("items,target,expected", [
    ([], 5, -1), ([3, 8, 15, 21, 34, 55], 21, 3),
    ([3, 8, 15, 21, 34, 55], 4, -1), ([3, 8], 8, 1), ([3], 3, 0),
])
def test_search(items, target, expected):
    assert a.binary_search(items, target) == expected


def test_sort():
    items = [42, 7, 19, 7, 3, 25]
    result = a.merge_sort(items)
    assert result == [3, 7, 7, 19, 25, 42]
    assert result is not items and items == [42, 7, 19, 7, 3, 25]
    pairs = [(3, "Madurai"), (2, "Karur"), (1, "Madurai")]
    assert a.merge_sort(pairs, key=lambda p: p[1]) == [pairs[1], pairs[0], pairs[2]]


# AI-assisted (ChatGPT): duplicate IDs and equal-weight parcels.
def test_duplicates():
    ids = ["VPS1005", "VPS1002", "VPS1002", "VPS1005", "VPS1002"]
    assert a.find_duplicates(ids) == ["VPS1002", "VPS1005"]


def test_heaviest():
    parcels = [("VPS1013", 12), ("VPS1003", 12), ("VPS1012", 18.4)]
    assert a.top_k_heaviest(parcels, 0) == []
    assert a.top_k_heaviest(parcels, 2) == ["VPS1012", "VPS1003"]
    assert a.top_k_heaviest(parcels, 5) == ["VPS1012", "VPS1003", "VPS1013"]


# AI-assisted (ChatGPT): roads and route edge cases.
def test_routes():
    with open("data/roads.csv", newline="") as file:
        rows = csv.DictReader(file)
        graph = a.build_graph([(r["from"], r["to"], int(r["km"])) for r in rows])
    start = "Tiruchirappalli"
    assert graph["Karur"][start] == graph[start]["Karur"] == 80
    assert a.shortest_route(graph, start, "Madurai") == (165, [start, "Dindigul", "Madurai"])
    assert a.shortest_route(graph, start, "Rameswaram") == (None, [])
    assert a.shortest_route(graph, start, start) == (0, [start])
    with pytest.raises(ValueError, match="^Unknown town: Trichy$"):
        a.shortest_route(graph, "Trichy", "Madurai")

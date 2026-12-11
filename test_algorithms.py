from algorithms import (
    binary_search,
    linear_search,
    bubble_sort,
    merge_sort,
    find_duplicates,
    top_k_heaviest,
    build_graph,
    shortest_route
)


# Binary Search Tests

def test_binary_search_found():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2


def test_binary_search_not_found():
    assert binary_search([1, 3, 5, 7, 9], 4) == -1


def test_binary_search_empty():
    assert binary_search([], 10) == -1


# Linear Search Tests

def test_linear_search_found():
    assert linear_search([10, 20, 30], 20) == 1


def test_linear_search_not_found():
    assert linear_search([10, 20, 30], 40) == -1


# Bubble Sort Tests

def test_bubble_sort():
    assert bubble_sort([5, 2, 8, 1]) == [1, 2, 5, 8]


def test_bubble_sort_empty():
    assert bubble_sort([]) == []


# Merge Sort Tests

def test_merge_sort():
    assert merge_sort([5, 2, 8, 1]) == [1, 2, 5, 8]


def test_merge_sort_empty():
    assert merge_sort([]) == []


def test_merge_sort_stable():
    items = [("A", 2), ("B", 1), ("C", 2)]
    result = merge_sort(items, key=lambda item: item[1])

    assert result == [("B", 1), ("A", 2), ("C", 2)]


def test_merge_sort_does_not_modify_original():
    items = [5, 2, 8, 1]
    merge_sort(items)

    assert items == [5, 2, 8, 1]


# Duplicate Detection Tests

def test_find_duplicates():
    ids = ["VPS1", "VPS2", "VPS1", "VPS3", "VPS2"]

    assert find_duplicates(ids) == ["VPS1", "VPS2"]


def test_find_duplicates_empty():
    assert find_duplicates([]) == []


def test_find_duplicates_no_duplicates():
    assert find_duplicates(["VPS1", "VPS2", "VPS3"]) == []


# Top K Heaviest Parcel Tests

def test_top_k_heaviest():
    parcels = [
        ("VPS1003", 10),
        ("VPS1001", 25),
        ("VPS1002", 25),
        ("VPS1004", 5)
    ]

    assert top_k_heaviest(parcels, 2) == ["VPS1001", "VPS1002"]


def test_top_k_heaviest_more_than_count():
    parcels = [
        ("VPS1001", 10),
        ("VPS1002", 20)
    ]

    assert top_k_heaviest(parcels, 5) == ["VPS1002", "VPS1001"]


def test_top_k_heaviest_zero():
    parcels = [("VPS1001", 10), ("VPS1002", 20)]

    assert top_k_heaviest(parcels, 0) == []


# Graph Building Tests

def test_build_graph():
    rows = [
        ("Madurai", "Chennai", 450),
        ("Madurai", "Trichy", 130)
    ]

    graph = build_graph(rows)

    assert graph["Madurai"]["Chennai"] == 450
    assert graph["Chennai"]["Madurai"] == 450
    assert graph["Madurai"]["Trichy"] == 130


def test_build_graph_empty():
    assert build_graph([]) == {}


# Shortest Route Tests

def test_shortest_route():
    graph = {
        "A": {"B": 5, "C": 10},
        "B": {"A": 5, "C": 3},
        "C": {"A": 10, "B": 3}
    }

    distance, route = shortest_route(graph, "A", "C")

    assert distance == 8
    assert route == ["A", "B", "C"]


def test_shortest_route_same_town():
    graph = {
        "A": {"B": 5},
        "B": {"A": 5}
    }

    assert shortest_route(graph, "A", "A") == (0, ["A"])


def test_shortest_route_no_path():
    graph = {
        "A": {"B": 5},
        "B": {"A": 5},
        "C": {}
    }

    assert shortest_route(graph, "A", "C") == (None, [])


def test_shortest_route_unknown_town():
    graph = {"A": {"B": 5}, "B": {"A": 5}}

    try:
        shortest_route(graph, "A", "Z")
        assert False, "Expected ValueError"
    except ValueError as error:
        assert str(error) == "Unknown town: Z"

import heapq


def binary_search(sorted_items, target):
    """Return the index of target in sorted_items, or -1 if not found."""
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def linear_search(numbers, target):
    """Return the index of target using linear search, or -1 if not found."""
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i

    return -1


def bubble_sort(numbers):
    """Return a sorted copy of numbers using bubble sort."""
    result = numbers.copy()
    n = len(result)

    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result


def merge_sort(items, key=None):
    """Return a stable sorted copy of items using merge sort."""
    if len(items) <= 1:
        return items.copy()

    mid = len(items) // 2

    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    return merge(left, right, key)


def merge(left, right, key=None):
    """Merge two sorted lists into one sorted list."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_value = left[i] if key is None else key(left[i])
        right_value = right[j] if key is None else key(right[j])

        if left_value <= right_value:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def find_duplicates(ids):
    """Return duplicate IDs once each, sorted alphabetically."""
    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)


def top_k_heaviest(parcels, k):
    """Return IDs of the k heaviest parcels in descending weight order."""
    if k <= 0:
        return []

    sorted_parcels = merge_sort(
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel[0] for parcel in sorted_parcels[:k]]


def build_graph(rows):
    """Build an undirected graph from road connections."""
    graph = {}

    for town_a, town_b, km in rows:
        if town_a not in graph:
            graph[town_a] = {}

        if town_b not in graph:
            graph[town_b] = {}

        graph[town_a][town_b] = km
        graph[town_b][town_a] = km

    return graph


def shortest_route(graph, start, end):
    """Find the shortest route between two towns using Dijkstra's algorithm."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")

    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    distances = {town: float("inf") for town in graph}
    distances[start] = 0

    previous = {}
    queue = [(0, start)]

    while queue:
        current_distance, current_town = heapq.heappop(queue)

        if current_distance > distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbor, distance in graph[current_town].items():
            new_distance = current_distance + distance

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_town
                heapq.heappush(queue, (new_distance, neighbor))

    if distances[end] == float("inf"):
        return None, []

    route = []
    town = end

    while town in previous:
        route.append(town)
        town = previous[town]

    route.append(start)
    route.reverse()

    return distances[end], route

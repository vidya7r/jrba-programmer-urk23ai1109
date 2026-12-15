"""Vaigai Parcel Service algorithms."""

import heapq

def binary_search(sorted_items, target):
    """Return the first matching index or -1."""

    low = 0
    high = len(sorted_items)

    while low < high:
        mid = (low + high) // 2

        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid

    if low < len(sorted_items) and sorted_items[low] == target:
        return low

    return -1

def merge_sort(items, key=None):
    """Return a new sorted list without modifying the original."""

    data = [(key(item) if key is not None else item, item)
            for item in items]

    n = len(data)
    width = 1

    while width < n:
        merged = []

        for start in range(0, n, 2 * width):
            middle = min(start + width, n)
            end = min(start + 2 * width, n)

            left = start
            right = middle

            while left < middle and right < end:
                if data[right][0] < data[left][0]:
                    merged.append(data[right])
                    right += 1
                else:
                    merged.append(data[left])
                    left += 1

            merged.extend(data[left:middle])
            merged.extend(data[right:end])

        data = merged
        width *= 2

    return [item for _, item in data]

def find_duplicates(ids):
    """Return duplicate IDs once each in ascending order."""

    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    if not duplicates:
        return []

    valid_format = all(
        len(code) == 7
        and code.startswith("VPS")
        and code.isascii()
        and code[3:].isdigit()
        for code in duplicates
    )

    if not valid_format:
        return merge_sort(duplicates)

    result = list(duplicates)

    for position in range(6, 2, -1):
        buckets = [[] for _ in range(10)]

        for code in result:
            digit = int(code[position])
            buckets[digit].append(code)

        result = [
            code
            for bucket in buckets
            for code in bucket
        ]

    return result

def top_k_heaviest(parcels, k):
    """Return the IDs of the k heaviest parcels."""

    if k <= 0:
        return []

    selected = heapq.nsmallest(
        k,
        parcels,
        key=lambda parcel: (-parcel[1], parcel[0])
    )

    return [parcel_id for parcel_id, _ in selected]

def build_graph(rows):
    """Build a bidirectional graph of towns and road distances."""

    graph = {}

    for source, destination, distance in rows:
        graph.setdefault(source, {})
        graph.setdefault(destination, {})

        existing = graph[source].get(destination, distance)
        shortest = min(existing, distance)

        graph[source][destination] = shortest
        graph[destination][source] = shortest

    return graph

def shortest_route(graph, start, end):
    """Return the shortest distance and route between towns."""

    for town in (start, end):
        if town not in graph:
            raise ValueError(f"Unknown town: {town}")

    if start == end:
        return 0, [start]

    distances = {start: 0}
    previous = {}
    queue = [(0, start)]

    while queue:
        current_distance, current_town = heapq.heappop(queue)

        if current_distance != distances[current_town]:
            continue

        if current_town == end:
            path = [end]

            while path[-1] != start:
                path.append(previous[path[-1]])

            path.reverse()
            return current_distance, path

        for neighbour, distance in graph[current_town].items():
            new_distance = current_distance + distance

            if new_distance < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_distance
                previous[neighbour] = current_town

                heapq.heappush(
                    queue,
                    (new_distance, neighbour)
                )

    return None, []

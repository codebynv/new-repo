"""O(1) LRU Cache implementation and Dijkstra's shortest-path algorithm.

Level: Advanced
Author: Nirav Vala

Sample Output:
    LRU Cache capacity=2: get('a') after eviction -> None
    Shortest distances from 'A': {'A': 0, 'B': 3, 'C': 1, 'D': 4}
"""

from collections import OrderedDict
import heapq
from typing import Optional


class LRUCache:
    """Least-Recently-Used cache supporting O(1) average get and put."""

    def __init__(self, capacity: int) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int):
            raise TypeError("capacity must be an integer")
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self.capacity = capacity
        self._store: OrderedDict[str, int] = OrderedDict()

    def get(self, key: str) -> Optional[int]:
        """Return cached value and mark key as recently used, else None."""
        if key not in self._store:
            return None
        self._store.move_to_end(key)
        return self._store[key]

    def put(self, key: str, value: int) -> None:
        """Insert or update key, evicting least-recently-used key if full."""
        if key in self._store:
            self._store.move_to_end(key)
        self._store[key] = value
        if len(self._store) > self.capacity:
            self._store.popitem(last=False)


def dijkstra_shortest_paths(
    graph: dict[str, list[tuple[str, int]]],
    source: str,
) -> dict[str, int]:
    """Compute shortest path distances from `source` for non-negative weights."""
    if source not in graph:
        raise KeyError(f"Unknown source node: {source}")

    distances: dict[str, int] = {source: 0}
    heap: list[tuple[int, str]] = [(0, source)]

    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue

        for neighbor, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            new_dist = dist + weight
            if new_dist < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))

    return distances


def main() -> None:
    """Demonstrate O(1) LRU cache eviction and Dijkstra shortest paths."""
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1  # 'b' becomes LRU
    cache.put("c", 3)           # evicts 'b'
    assert cache.get("b") is None
    assert cache.get("c") == 3

    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    shortest = dijkstra_shortest_paths(graph, "A")
    assert shortest == {"A": 0, "C": 1, "B": 3, "D": 4}

    print("LRU Cache get('b') after eviction:", cache.get("b"))
    print("Dijkstra shortest paths from 'A':", shortest)


if __name__ == "__main__":
    main()

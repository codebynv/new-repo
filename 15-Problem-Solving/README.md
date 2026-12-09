# 15 - Problem Solving

Classic algorithmic problem solving in Python: hash-map lookups, stack-based
parsing, interval merging, binary search variants, LRU caching, and shortest
paths with priority queues.

## Topics Covered

- Two Sum in `O(n)` using hash maps and balanced parentheses via stack
- Merging overlapping intervals and first/last binary search bounds
- `LRUCache` (`O(1)` get/put) and Dijkstra's shortest-path algorithm (`heapq`)

## Programs

| File | Level | Description |
| :--- | :--- | :--- |
| [01_two_sum_and_valid_parentheses.py](01_two_sum_and_valid_parentheses.py) | Beginner | `O(n)` Two Sum and stack-based balanced bracket validator |
| [02_merge_intervals_and_binary_search.py](02_merge_intervals_and_binary_search.py) | Intermediate | Interval merging and lower/upper bound binary search |
| [03_lru_cache_and_dijkstra.py](03_lru_cache_and_dijkstra.py) | Advanced | `O(1)` LRU Cache (`OrderedDict`) and Dijkstra shortest path |

## Running the Examples

```bash
python 01_two_sum_and_valid_parentheses.py
python 02_merge_intervals_and_binary_search.py
python 03_lru_cache_and_dijkstra.py
```

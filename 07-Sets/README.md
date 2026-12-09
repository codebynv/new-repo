# 07 - Sets

Unordered collections of unique, hashable items in Python: set algebra,
O(1) membership checks, duplicate detection, and immutable `frozenset`s.

## Topics Covered

- Creating sets, safe `.discard()` vs `.remove()`, and set comprehensions
- Union (`|`), intersection (`&`), difference (`-`), and symmetric difference (`^`)
- Duplicate extraction, subset/disjoint verification, and pangram detection
- `frozenset` keys, role-based access control (RBAC) diffing, and Jaccard similarity

## Programs

| File | Level | Description |
| :--- | :--- | :--- |
| [01_set_operations_basics.py](01_set_operations_basics.py) | Beginner | Union, intersection, difference, and symmetric difference on tags |
| [02_membership_and_duplicate_finder.py](02_membership_and_duplicate_finder.py) | Intermediate | Duplicate detection, subset/disjoint checks, and pangram verifier |
| [03_frozenset_and_permission_analyzer.py](03_frozenset_and_permission_analyzer.py) | Advanced | `frozenset` RBAC role comparison and Jaccard similarity |

## Running the Examples

```bash
python 01_set_operations_basics.py
python 02_membership_and_duplicate_finder.py
python 03_frozenset_and_permission_analyzer.py
```

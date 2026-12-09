"""Frozenset usage, RBAC permission auditing, and Jaccard similarity.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    jaccard_similarity({'a', 'b', 'c'}, {'b', 'c', 'd'}) -> 0.5
    audit_role_escalation({'read'}, {'read', 'write', 'delete'})
        -> {'added': ['delete', 'write'], 'removed': []}
"""

from typing import Hashable


def jaccard_similarity(first: set[Hashable], second: set[Hashable]) -> float:
    """Compute Jaccard similarity |A & B| / |A | B| in [0.0, 1.0].

    Two empty sets are defined to have similarity 1.0.
    """
    if not first and not second:
        return 1.0
    union_size = len(first | second)
    return len(first & second) / union_size


def audit_role_escalation(
    current_perms: frozenset[str],
    requested_perms: frozenset[str],
) -> dict[str, list[str]]:
    """Compare immutable role permission sets and report added/removed rights."""
    return {
        "added": sorted(requested_perms - current_perms),
        "removed": sorted(current_perms - requested_perms),
        "retained": sorted(current_perms & requested_perms),
    }


def index_role_bundles() -> dict[frozenset[str], str]:
    """Demonstrate using frozenset values as dictionary keys."""
    return {
        frozenset({"read"}): "viewer",
        frozenset({"read", "write"}): "editor",
        frozenset({"read", "write", "delete"}): "admin",
    }


def main() -> None:
    """Demonstrate frozenset keys, RBAC diffing, and Jaccard similarity."""
    bundles = index_role_bundles()
    viewer_key = frozenset({"read"})
    admin_key = frozenset({"read", "write", "delete"})

    assert bundles[viewer_key] == "viewer"
    assert bundles[admin_key] == "admin"

    audit = audit_role_escalation(viewer_key, admin_key)
    assert audit == {
        "added": ["delete", "write"],
        "removed": [],
        "retained": ["read"],
    }

    sim = jaccard_similarity({"python", "git", "sql"}, {"python", "git", "rust"})
    assert round(sim, 2) == 0.50

    print("Role lookup for {'read'}:", bundles[viewer_key])
    print("Permission audit (viewer -> admin):", audit)
    print(f"Jaccard similarity: {sim:.2f}")


if __name__ == "__main__":
    main()

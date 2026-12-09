"""Core set algebra operations: union, intersection, difference, and symmetric diff.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    compare_skills({'python', 'git', 'sql'}, {'python', 'docker', 'git'})
        -> common: ['git', 'python'], only_first: ['sql'], ...
"""


def compare_tag_sets(
    first: set[str],
    second: set[str],
) -> dict[str, list[str]]:
    """Compute sorted set algebra comparisons between two string sets."""
    if not isinstance(first, set) or not isinstance(second, set):
        raise TypeError("Both arguments must be set instances")

    return {
        "all_combined": sorted(first | second),
        "common": sorted(first & second),
        "only_first": sorted(first - second),
        "only_second": sorted(second - first),
        "exclusive_either": sorted(first ^ second),
    }


def safe_discard(items: set[str], target: str) -> bool:
    """Remove `target` from `items` if present without raising KeyError."""
    existed = target in items
    items.discard(target)
    return existed


def main() -> None:
    """Demonstrate set operations and safe element removal."""
    backend = {"python", "sql", "git", "fastapi"}
    devops = {"git", "docker", "linux", "python"}

    report = compare_tag_sets(backend, devops)
    assert report["common"] == ["git", "python"]
    assert report["only_first"] == ["fastapi", "sql"]
    assert report["only_second"] == ["docker", "linux"]
    assert report["exclusive_either"] == ["docker", "fastapi", "linux", "sql"]

    assert safe_discard(backend, "sql") is True
    assert safe_discard(backend, "nonexistent") is False

    for label, values in report.items():
        print(f"{label:>16}: {values}")


if __name__ == "__main__":
    main()

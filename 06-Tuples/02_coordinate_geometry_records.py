"""Immutable coordinate geometry calculations using tuples.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    euclidean_distance((0, 0), (3, 4)) -> 5.0
    midpoint((2, 4), (6, 10)) -> (4.0, 7.0)
"""

import math

Point2D = tuple[float, float]


def _validate_point(point: Point2D) -> None:
    """Ensure a 2D point is a 2-tuple of finite numbers."""
    if not isinstance(point, tuple) or len(point) != 2:
        raise ValueError("Point must be a 2-tuple (x, y)")
    for coord in point:
        if isinstance(coord, bool) or not isinstance(coord, (int, float)):
            raise TypeError("Coordinates must be numeric")


def euclidean_distance(p1: Point2D, p2: Point2D) -> float:
    """Calculate straight-line Euclidean distance between two 2D points."""
    _validate_point(p1)
    _validate_point(p2)
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def manhattan_distance(p1: Point2D, p2: Point2D) -> float:
    """Calculate grid-based Manhattan distance between two 2D points."""
    _validate_point(p1)
    _validate_point(p2)
    return float(abs(p2[0] - p1[0]) + abs(p2[1] - p1[1]))


def midpoint(p1: Point2D, p2: Point2D) -> Point2D:
    """Return the midpoint of the segment connecting p1 and p2."""
    _validate_point(p1)
    _validate_point(p2)
    return ((p1[0] + p2[0]) / 2.0, (p1[1] + p2[1]) / 2.0)


def bounding_box(points: list[Point2D]) -> tuple[Point2D, Point2D]:
    """Return ((min_x, min_y), (max_x, max_y)) enclosing all given points."""
    if not points:
        raise ValueError("points list cannot be empty")
    for pt in points:
        _validate_point(pt)

    xs = [pt[0] for pt in points]
    ys = [pt[1] for pt in points]
    return (min(xs), min(ys)), (max(xs), max(ys))


def main() -> None:
    """Demonstrate tuple-based coordinate geometry calculations."""
    origin: Point2D = (0, 0)
    target: Point2D = (3, 4)

    dist = euclidean_distance(origin, target)
    m_dist = manhattan_distance(origin, target)
    mid = midpoint((2, 4), (6, 10))
    bbox = bounding_box([(1, 5), (-2, 3), (4, -1)])

    assert dist == 5.0
    assert m_dist == 7.0
    assert mid == (4.0, 7.0)
    assert bbox == ((-2, -1), (4, 5))

    print(f"Euclidean distance {origin} -> {target}: {dist}")
    print(f"Manhattan distance {origin} -> {target}: {m_dist}")
    print(f"Midpoint (2, 4) & (6, 10): {mid}")
    print(f"Bounding box: {bbox}")


if __name__ == "__main__":
    main()

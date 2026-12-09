"""2D matrix operations and fixed-size sliding window maximum sum.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    transpose([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
    max_subarray_sum_k([2, 1, 5, 1, 3, 2], 3) -> 9
"""

Matrix = list[list[float]]


def _validate_matrix(matrix: Matrix) -> tuple[int, int]:
    """Validate that a matrix is non-empty and rectangular."""
    if not matrix or not matrix[0]:
        raise ValueError("Matrix cannot be empty")
    cols = len(matrix[0])
    if any(len(row) != cols for row in matrix):
        raise ValueError("Matrix rows must all have equal length")
    return len(matrix), cols


def transpose(matrix: Matrix) -> Matrix:
    """Return the transpose of a valid rectangular matrix."""
    rows, cols = _validate_matrix(matrix)
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


def multiply_matrices(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two compatible matrices A (m x n) and B (n x p)."""
    rows_a, cols_a = _validate_matrix(a)
    rows_b, cols_b = _validate_matrix(b)
    if cols_a != rows_b:
        raise ValueError(
            f"Incompatible dimensions: ({rows_a}x{cols_a}) * ({rows_b}x{cols_b})"
        )

    return [
        [
            sum(a[i][k] * b[k][j] for k in range(cols_a))
            for j in range(cols_b)
        ]
        for i in range(rows_a)
    ]


def max_subarray_sum_k(numbers: list[float], k: int) -> float:
    """Compute the maximum sum of any contiguous subarray of length k in O(n)."""
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k must be an integer")
    if k < 1 or k > len(numbers):
        raise ValueError("k must satisfy 1 <= k <= len(numbers)")

    window_sum = float(sum(numbers[:k]))
    best_sum = window_sum
    for idx in range(k, len(numbers)):
        window_sum += numbers[idx] - numbers[idx - k]
        if window_sum > best_sum:
            best_sum = window_sum
    return best_sum


def main() -> None:
    """Demonstrate matrix math and sliding-window optimization."""
    mat = [[1, 2, 3], [4, 5, 6]]
    t_mat = transpose(mat)
    assert t_mat == [[1, 4], [2, 5], [3, 6]]

    prod = multiply_matrices([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    assert prod == [[19, 22], [43, 50]]

    best_window = max_subarray_sum_k([2, 1, 5, 1, 3, 2], 3)
    assert best_window == 9.0

    print("Transpose:", t_mat)
    print("Matrix product:", prod)
    print("Max sliding window sum (k=3):", best_window)


if __name__ == "__main__":
    main()

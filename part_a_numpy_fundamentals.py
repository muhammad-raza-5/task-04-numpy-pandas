"""
Part A – NumPy Fundamentals (40 Marks)
Demonstrates array creation, manipulation, broadcasting, vectorization, and linear algebra.
"""

import time
import numpy as np


def section(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print('=' * 60)


# ---------------------------------------------------------------------------
# 1. Array Creation
# ---------------------------------------------------------------------------
def array_creation():
    section("1. Array Creation")

    # One-dimensional arrays
    arr_from_list = np.array([1, 2, 3, 4, 5])
    arr_zeros = np.zeros(5)
    arr_ones = np.ones(5)
    arr_range = np.arange(0, 10, 2)          # start, stop, step
    arr_linspace = np.linspace(0, 1, 5)      # evenly spaced values

    print("1D from list:     ", arr_from_list)
    print("1D zeros:         ", arr_zeros)
    print("1D ones:          ", arr_ones)
    print("1D arange:        ", arr_range)
    print("1D linspace:      ", arr_linspace)

    # Multi-dimensional arrays
    arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
    arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    arr_identity = np.eye(3)
    arr_random = np.random.rand(2, 3)

    print("\n2D array:\n", arr_2d)
    print("Shape:", arr_2d.shape, "| Dtype:", arr_2d.dtype)
    print("\n3D array shape:", arr_3d.shape)
    print("\nIdentity matrix:\n", arr_identity)
    print("\nRandom 2x3:\n", arr_random)


# ---------------------------------------------------------------------------
# 2. Array Manipulation
# ---------------------------------------------------------------------------
def array_manipulation():
    section("2. Array Manipulation")

    arr = np.arange(1, 13)
    print("Original 1D:", arr)

    # Indexing and slicing
    print("First element:     ", arr[0])
    print("Last element:      ", arr[-1])
    print("Slice [2:6]:       ", arr[2:6])
    print("Every 2nd element: ", arr[::2])

    matrix = arr.reshape(3, 4)
    print("\nReshaped to 3x4:\n", matrix)
    print("Element [1,2]:     ", matrix[1, 2])
    print("Row 1:             ", matrix[1, :])
    print("Column 2:          ", matrix[:, 2])

    # Reshaping and flattening
    reshaped = matrix.reshape(2, 6)
    flattened = matrix.flatten()
    print("\nReshaped to 2x6:\n", reshaped)
    print("Flattened:         ", flattened)

    # Basic mathematical operations
    a = np.array([1, 2, 3, 4])
    b = np.array([10, 20, 30, 40])
    print("\nElement-wise add:  ", a + b)
    print("Element-wise mult: ", a * b)
    print("Square root:       ", np.sqrt(a.astype(float)))
    print("Sum:               ", np.sum(a))
    print("Mean:              ", np.mean(a))


# ---------------------------------------------------------------------------
# 3. Broadcasting
# ---------------------------------------------------------------------------
def broadcasting_demo():
    section("3. Broadcasting")

    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    row_vector = np.array([10, 20, 30])

    # Add a row vector to every row of the matrix
    result = matrix + row_vector
    print("Matrix:\n", matrix)
    print("Row vector:", row_vector)
    print("Matrix + row_vector (broadcast):\n", result)

    # Scalar broadcasting
    scaled = matrix * 2
    print("\nMatrix * 2 (scalar broadcast):\n", scaled)

    # Column broadcasting
    col_vector = np.array([[1], [2], [3]])
    col_result = matrix + col_vector
    print("\nColumn vector:\n", col_vector)
    print("Matrix + column_vector:\n", col_result)

    print("\n--- Advantages of Broadcasting ---")
    print("1. Memory efficient: avoids creating large temporary copies.")
    print("2. Faster execution: operations run in optimized C code.")
    print("3. Cleaner code: no explicit loops needed for element-wise ops.")
    print("4. Enables operations between arrays of different shapes safely.")


# ---------------------------------------------------------------------------
# 4. Vectorization vs Python Loops
# ---------------------------------------------------------------------------
def vectorization_comparison():
    section("4. Vectorization vs Python Loops")

    size = 1_000_000
    data = list(range(size))
    np_data = np.arange(size, dtype=np.float64)

    # Python loop: square each element
    start = time.perf_counter()
    loop_result = [x ** 2 for x in data]
    loop_time = time.perf_counter() - start

    # NumPy vectorized: square each element
    start = time.perf_counter()
    vec_result = np_data ** 2
    vec_time = time.perf_counter() - start

    print(f"Dataset size: {size:,} elements")
    print(f"Python loop time:      {loop_time:.4f} seconds")
    print(f"NumPy vectorized time: {vec_time:.4f} seconds")
    print(f"Speedup:               {loop_time / vec_time:.1f}x faster with NumPy")
    print(f"Results match:         {loop_result[100] == vec_result[100]}")


# ---------------------------------------------------------------------------
# 5. Linear Algebra
# ---------------------------------------------------------------------------
def linear_algebra():
    section("5. Linear Algebra")

    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])

    # Dot product (1D)
    vec1 = np.array([1, 2, 3])
    vec2 = np.array([4, 5, 6])
    dot_1d = np.dot(vec1, vec2)
    print("1D dot product:", dot_1d, f"= {1*4 + 2*5 + 3*6}")

    # Matrix multiplication
    mat_mul = np.matmul(a, b)
    print("\nMatrix A:\n", a)
    print("Matrix B:\n", b)
    print("Matrix multiplication (A @ B):\n", mat_mul)

    # Transpose
    transpose = a.T
    print("Transpose of A:\n", transpose)

    # Inverse (only for square, non-singular matrices)
    inverse = np.linalg.inv(a)
    identity_check = np.round(a @ inverse, decimals=10)
    print("Inverse of A:\n", inverse)
    print("A @ A_inv (should be identity):\n", identity_check)

    # Determinant
    det = np.linalg.det(a)
    print(f"Determinant of A: {det}")


def main():
    print("PKCERT Task 04 – Part A: NumPy Fundamentals")
    array_creation()
    array_manipulation()
    broadcasting_demo()
    vectorization_comparison()
    linear_algebra()
    print("\n" + "=" * 60)
    print("  Part A completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()

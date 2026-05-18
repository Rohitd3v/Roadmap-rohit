# math_practice/numpy_intro.py
import numpy as np

def numpy_demo():
    # Create arrays
    v = np.array([1, 2, 3])
    M = np.array([[1, 2], [3, 4]])
    print(f"Vector: {v}, Shape: {v.shape}")
    print(f"Matrix:\n{M}, Shape: {M.shape}")

    # Dot products
    a = np.array([1, 2])
    b = np.array([3, 4])
    print(f"Dot: {np.dot(a, b)}")

    # Matrix multiplication
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    print(f"MatMul:\n{np.matmul(A, B)}")

    # Reshape
    C = np.arange(6).reshape(2, 3)
    print(f"Reshaped:\n{C}")

if __name__ == "__main__":
    numpy_demo()

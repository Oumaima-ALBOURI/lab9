import numpy as np

print("\n=== Task 5.1 ===")
a = np.array([1, 2, 3], dtype=np.float32)
b = a.astype(np.int32)
print(a, a.dtype, a.nbytes)
print(b, b.dtype, b.nbytes)

print("\n=== Task 5.2 ===")
print(np.eye(4))
print(np.full((2, 2), 7))
print(np.arange(12).reshape(4, 3))

print("\n=== Task 5.3 ===")
M = np.array([[1, 2], [3, 4]])
v = np.array([1, 4, 9, 16])
print(M * 10)
print(np.sqrt(v))

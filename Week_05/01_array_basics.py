import numpy as np


marks = np.array([78, 85, 91, 66, 88])
matrix = np.arange(12).reshape(3, 4)
images = np.zeros((2, 4, 4))
identity = np.eye(4)
values = np.linspace(0, 1, 10)

print("For marks")
print("Shape:", marks.shape)
print("Dimensions (ndim):", marks.ndim)
print("Size:", marks.size)
print("Data Type (dtype):", marks.dtype)

print("For matrix")
print("Shape:", matrix.shape)
print("Dimensions (ndim):", matrix.ndim)
print("Size:", matrix.size)
print("Data Type (dtype):", matrix.dtype)

print("For images")
print("Shape:", images.shape)
print("Dimensions (ndim):", images.ndim)
print("Size:", images.size)
print("Data Type (dtype):", images.dtype)

print("For shape")
print("Shape:", identity.shape)
print("Dimensions (ndim):", identity.ndim)
print("Size:", identity.size)
print("Data Type (dtype):", identity.dtype)

print("For values")
print("Shape:", values.shape)
print("Dimensions (ndim):", values.ndim)
print("Size:", values.size)
print("Data Type (dtype):", values.dtype)


assert matrix.size == 12, f"Expected matrix.size to be 12, got {matrix.size}"
assert images.ndim == 3, f"Expected images.ndim to be 3, got {images.ndim}"

print("\nAll tests passed successfully!")
import numpy as np



original = np.array([10, 20, 30, 40, 50])
view = original[1:4]

view[0] = 999

print(original)


# C2. Protect the source

independent = original[1:4].copy()

independent[0] = 555

print(independent)
print(original)


# C3. Transform shapes

values = np.arange(1, 13)

reshaped = values.reshape(3, 4)
print(reshaped)
print(reshaped.shape)

transposed = reshaped.T
print(transposed)
print(transposed.shape)

flattened = reshaped.flatten()
print(flattened)
print(flattened.shape)

array1 = np.array([[1, 2], [3, 4]])
array2 = np.array([[5, 6], [7, 8]])

vertical = np.vstack((array1, array2))
print(vertical)
print(vertical.shape)

horizontal = np.hstack((array1, array2))
print(horizontal)
print(horizontal.shape)

parts = np.split(np.arange(12), 3)

print(parts)
print(parts[0].shape)
print(parts[1].shape)
print(parts[2].shape)
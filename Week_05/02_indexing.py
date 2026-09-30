import numpy as np

data = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160],
])


# Prediction: Expected values are [10 20 30 40]
print("First row:")
print(data[0])



# Prediction: Expected values are [40 80 120 160]
print("\nLast column:")
print(data[:, -1])



# Prediction: Expected shape is (2, 2)
# Expected values are:
# [[ 60  70]
#  [100 110]]
print("\nMiddle 2 x 2 block:")
print(data[1:3, 1:3])



# Prediction: Expected shape is (2, 4)
# Expected values are:
# [[ 10  20  30  40]
#  [ 90 100 110 120]]
print("\nEvery second row:")
print(data[::2])


# 5. Values greater than 75
# Prediction: Expected values are [80 90 100 110 120 130 140 150 160]
print("\nValues greater than 75:")
print(data[data > 75])


# 6. Values divisible by 20
# Prediction: Expected values are [20 40 60 80 100 120 140 160]
print("\nValues divisible by 20:")
print(data[(data % 20) == 0])


# 7. Combined condition
# Prediction: Expected values are [80 100 120]
print("\nValues greater than 75 and divisible by 20:")
print(data[(data > 75) & ((data % 20) == 0)])
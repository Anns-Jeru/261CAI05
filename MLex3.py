import numpy as np
# a) Extract third column
arr = np.array([
[10, 20, 30, 40],
[50, 60, 70, 80],
[90, 100, 110, 120]
])
third_column = arr[:, 2]
print("Third Column:")
print(third_column)

# b) Reverse a 1D array
arr1 = np.array([1, 2, 3, 4, 5])
print("\nReversed Array:")
print(arr1[::-1])

# c) Matrix multiplication
A = np.array([
[1, 2, 3],
[4, 5, 6]
])
B = np.array([
[7, 8, 9, 10],
[11, 12, 13, 14],
[15, 16, 17, 18]
])
C = A @ B
print("\nMatrix Multiplication:")
print(C)

# d) Determinant
D = np.array([
[1, 2, 3],
[0, 4, 5],
[1, 0, 6]
])
det = np.linalg.det(D)
print("\nDeterminant:")
print(det)

'''
OUTPUT:
Third Column:
[ 30  70 110]

Reversed Array:
[5 4 3 2 1]

Matrix Multiplication:
[[ 74  80  86  92]
 [173 188 203 218]]

Determinant:
22.000000000000004
'''

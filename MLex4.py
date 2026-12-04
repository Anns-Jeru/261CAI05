import numpy as np
# a)Generate a random 2D array
arr = np.random.randint(1, 20, size=(3, 4))
print("Array:")
print(arr)
# Mean along axis 0 (column-wise)
print("Mean along axis 0:")
print(np.mean(arr, axis=0))
# Mean along axis 1 (row-wise)
print("Mean along axis 1:")
print(np.mean(arr, axis=1))

# b)
arr = np.array([12, 45, 7, 89, 23, 56, 10])
print("Array:", arr)
print("Minimum value:", np.min(arr))
print("Maximum value:", np.max(arr))

arr = np.array([[10, 20, 30],
[40, 15, 25]])
print("Column-wise minimum:", np.min(arr, axis=0))
print("Row-wise maximum:", np.max(arr, axis=1))

# c)
arr = np.array([10, 20, 30, 40, 50])
constant = 5
result = arr + constant
print("Original array:", arr)
print("After adding", constant,":", result)

# d)
arr = np.array([[1, 2, 3],
[4, 5, 6],
[7, 8, 9]])
# Different multiplier for each row
multipliers = np.array([2, 3, 4])
result = arr * multipliers[:, np.newaxis]
print("Original array:")
print(arr)
print("Multipliers:", multipliers)
print("Result:")
print(result)

OUTPUT:
[[ 1  4  8 18]
 [ 6 10  7  8]
 [12 19  4 16]]

Mean along axis 0:
[ 6.33333333 11.          6.33333333 14.        ]
Mean along axis 1:
[ 7.75  7.75 12.75]
 
Array: [12 45  7 89 23 56 10]
Minimum value: 7
Maximum value: 89
 
Column-wise minimum: [10 15 25]
Row-wise maximum: [30 40]
 
Original array: [10 20 30 40 50]
After adding 5 : [15 25 35 45 55]
Original array:
[[1 2 3]
 [4 5 6]
 [7 8 9]]
 
Multipliers: [2 3 4]
Result:
[[ 2  4  6]
 [12 15 18]
 [28 32 36]]

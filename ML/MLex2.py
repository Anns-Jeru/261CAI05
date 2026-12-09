import numpy as np

# a)
arr = np.linspace(0, 1, 10)
print(arr)

# b)
arr = np.eye(3)
print(arr)

# c)
arr = np.arange(10)
reshaped_arr = arr.reshape(2, 5)
print(reshaped_arr)

# d)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

v_stack = np.vstack((arr1, arr2))
print("Vertical Stacking:")
print(v_stack)

h_stack = np.hstack((arr1, arr2))
print("Horizontal Stacking:")
print(h_stack)

'''
OUTPUT:
[0.         0.11111111 0.22222222 0.33333333 0.44444444 0.55555556
 0.66666667 0.77777778 0.88888889 1.        ]
 
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
 
[[0 1 2 3 4]
 [5 6 7 8 9]]
 
Vertical Stacking:
[[1 2 3]
 [4 5 6]]
Horizontal Stacking:
[1 2 3 4 5 6]
'''

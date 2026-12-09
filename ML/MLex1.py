import numpy as np 

arr1=np.arange(10)
print("Array 1D:",arr1)

arr2=np.random.rand(3,4)
print("Array 2D:",arr2)

arr3=np.array([10,20,30,40,50])
mean=np.mean(arr3)
std=np.std(arr3)
print("Mean:",mean)
print("Standard:",std)

nor=(arr3-mean)/std
print("Normalization:",nor)


'''
OUTPUT:
Array 1D: [0 1 2 3 4 5 6 7 8 9]
Array 2D: [[0.49548458 0.81238898 0.39688777 0.82948878]
 [0.64332807 0.5258444  0.60620917 0.51930846]
 [0.17696016 0.7515012  0.99708846 0.31370163]]
Mean: 30.0
Standard: 14.142135623730951
Normalization: [-1.41421356 -0.70710678  0.          0.70710678  1.41421356]
'''

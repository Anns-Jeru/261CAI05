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

# 1-dimentional array is also called as vector
# 1 dimensional array is a collection of elements that can be represented as 1-dimensional array in python using numpy

# example :

import numpy as np
arr = np.array([10,20,30,40,50])
print(arr)
print("=====check data type ==========")
print(type(arr))
print("====single value of array using index====")
print(arr[0])
print("====minimum value of array====")
print(arr.min())
print("====maximum value of array====")                             
print(arr.max())
print("====sum of array====")
print(arr.sum())
print("====average of array====")
print(arr.mean())
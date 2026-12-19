# n-dimentional array is also called as tensor
# n dimensional array is a collection of elements that can be represented as n-dimensional array in python using numpy
# n-dimensional array is a generalized as scalar-vector and matrix array
# it is denoted a higher dimensional array [[[1,2],[3,4]],[[5,6],[7,8]]]

# example :

import numpy as np
arr = np.array([[[10, 20], [40, 50]], [[70, 80], [90, 100]]])
print(arr)
print("=====check data type ==========")
print(type(arr))
print("====single value of array using index====")
print(arr[0])
print(arr[1])
print(arr[2])

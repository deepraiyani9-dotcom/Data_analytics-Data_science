# 2-dimentional array is also called as matrix
# 2 dimensional array is a collection of elements that can be represented as 2-dimensional array in python using numpy
# 2-dimensional array is a rectangular array of valurs that can be indexed and sliced just like list...[[1,2],[3,4],[5,6]]

# example :

import numpy as np
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print(arr)
print("=====check data type ==========")
print(type(arr))
print("====single value of array using index====")
print(arr[0])
print(arr[1])
print(arr[2])

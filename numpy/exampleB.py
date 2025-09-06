import numpy as np

arr = np.array([[0,1,2,3,4,5,6,7,8,9],
                [10,11,12,13,14,15,16,17,18,19]])

print(arr)
lengths = [len(row) for row in arr]
print(lengths)
print(arr.shape) # shape
# Access [row,column]
print(arr[0,2])
print(arr[0])
# Specifc role
print(arr[0,:])
# specific column
print(arr[:,5])
print(arr[0,1:6:2]) # [startindex:endindex:stepsize]

arr[1,5] = 100
arr[:,4] = [10,20]
print(arr)

arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)
print('number of dimensions :', arr.ndim)


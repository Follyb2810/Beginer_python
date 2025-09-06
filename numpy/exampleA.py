import numpy as np

a = 'folly'
print(a.capitalize())  # Output: Folly

arr = np.array([1, 2, 3, 4, 5],dtype='int16') # int32
print(arr)             # Output: [1 2 3 4 5]
print(type(arr))       # Output: <class 'numpy.ndarray'>
print(np.__version__)  # Prints numpy version

# Tuple-based array creation
arr = np.array((1, 2, 3, 4, 5))
print(arr)             # Output: [1 2 3 4 5]

# number of dimensions
print(arr.ndim) # get dimension
print(arr.shape) #get shape
print(arr.dtype) # get type
print(arr.itemsize) # get size
print(arr.size) # get total size
print(arr.size * arr.itemsize) # total number
print(arr.nbytes)
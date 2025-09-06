import numpy as np

arr = np.array([
                [[1,2],[3,4]],
                [[5,6],[7,8]]
                ])
print(arr)
print(arr.ndim)
# Access [0,1,2]
print(arr[0,1,1])
print(arr[:,1,1])
print(arr[:,1,:])
b = arr[:,1,:]=[[9,9],[8,8]]
print(arr)
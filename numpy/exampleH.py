import numpy as np
# all 0 matrix 
arr = np.zeros(5)
print(arr)
print('next')
arr = np.zeros((2,3,4))
print(arr)
print('next')
arr = np.zeros((2,3,3,4))
print(arr)

# all 1 matrix
print('next all 1 matrix')
arr = np.ones((4,2,3))
print(arr)
# all mix number matrix
print('next all 1 matrix')
arr = np.full((2,2),88,dtype="int32") # float
print(arr)
# random matrix
arr = np.random.rand(4,2)
print(arr)
# random matrix
arr = np.random.randint(4,size=(3,3))
print(arr)
arr = np.random.randint(4,7,size=(3,3))
print(arr)
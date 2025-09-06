import numpy as np
#? algebra [row,colum]
a =np.ones((2,3))
b= np.full((3,2),2)
print(a)
print(b)
print(np.matmul(a,b))

# detrminant
c =np.identity(3)
d =np.linalg.det(c)
print(d)
import numpy as np
#? copy 
a =np.array([1,2,3])
b = a.copy()
b[0]= 200
print(a)
print(b)
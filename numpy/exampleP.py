import numpy as np
#? load file [row,colum]

data =np.genfromtxt('data.txt',delimiter=',')
print(data)
print(data.astype('int32'))
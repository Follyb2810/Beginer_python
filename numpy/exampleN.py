import numpy as np
#? reorganize [row,colum]
before =np.array([[1,2,3],[4,5,6]])
print(before)
print(before.shape)
after = before.reshape((6,1))
after = before.reshape((2,3))
after = before.reshape((3,2))
print(after)

#? vstack
v1 = np.array([1,2,3,4])
v2 = np.array([5,6,7,8])
vstack =np.vstack([v1,v2])
print(vstack)

#? hstack
h1 = np.ones((2,4))
h2 = np.zeros((2,2))
print(h1)
print(h2)
hstack = np.hstack([h1,h2])
print(hstack)

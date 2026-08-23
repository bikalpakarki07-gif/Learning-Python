import numpy as np
a=np.array([10,20,30,40,50,60,70,80,90,100])
b=np.arange(5,100,4)
print (a)

print (a.size)
print (a.ndim)
print (a.shape)
print(b.reshape(2,3,4))
print(b)

print (b.ndim)
print (b.shape)
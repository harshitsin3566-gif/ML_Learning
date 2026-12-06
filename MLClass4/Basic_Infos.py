import numpy as np 

a = np.array([2,4,6,8]) #form a list 
b = np.zeros(5)         #{0,0,0,0,0}
c = np.ones((2,3))      #2 rows, 3 columns of 1.0
d = np.arange(0,10,2)  #[0,2,4,6,8]
e = np.linspace(0,1,5) #5 evenly spaced 0 to 1

print(a)
print(b)

arr1 = np.array([[1, 2, 3],
[4, 5,6]])
 
print(arr1.shape)
print(arr1.ndim)
print(arr1.dtype)  # this can also show up type
print(arr1.size)

#Checking type of array  
print(type(arr1))

arr2 = np.array([10,20,30,40,50,60])
print(arr2[1:4]) # isme ab index 1 se open 4 tak jayega 
print(arr2[1:5:2]) # isme 2 ke gap se jayega  [20 40]
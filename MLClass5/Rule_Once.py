import numpy as np 

a = np.array([10,20,30])
print(a.shape)

# changing coloumns to rows and vce versa 
print(a.reshape(3,1))

# Adding an array to the reshaped array like an usual addition 
print(a.reshape(3,1) + np.array([0,1,2]))

# HOMEWORK
m = np.arange(12).reshape(3,4)
print(m)

# finding mean around this rows and columns 
m = np.arange(12).reshape(3,4)
print(m.mean())
print(m.mean(axis=0)) # Runs across the rows
print(m.mean(axis=1)) # runs across the columns

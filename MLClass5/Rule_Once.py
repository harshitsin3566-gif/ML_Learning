import numpy as np 

a = np.array([10,20,30])
print(a.shape)
print('--------------------------------')

# changing coloumns to rows and vce versa 
print(a.reshape(3,1))
print('--------------------------------')

# Adding an array to the reshaped array like an usual addition 
print(a.reshape(3,1) + np.array([0,1,2]))
print('--------------------------------')

# HOMEWORK
m = np.arange(12).reshape(3,4)
print(m)
print('--------------------------------')

# finding mean around this rows and columns 
m = np.arange(12).reshape(3,4)
print(m.mean())
print(m.mean(axis=0)) # Runs across the rows
print(m.mean(axis=1)) # runs across the columns
print('--------------------------------')

n = np.array([10,20,30])
np.where(n>15,1,0)
n.reshape(-1,1)
print (n)
print('--------------------------------')

# Question
# m = np.arange(12).reshape(3,4)
# 1.    Subtract each column mean from every row
# 2.    then devide by each column standard deviation (m.std(axis=0))
# 3.    check your answer every column must have a mean about 0 now

m = np.arange(12).reshape(3,4)
print ((m-(m.mean(axis=0)))/(m.std(axis=0)))    


l1 = [10,20,30,40]
for i in range(len(l1)):
    l1[i] += 5

print (l1)

# By usingnumpy 
import numpy as np
arr = np.array([10,0,30,40])

# This dosent changes the Array complelty
print(arr+5)
print (arr) 

# to change
arr = arr + 5
print(arr)
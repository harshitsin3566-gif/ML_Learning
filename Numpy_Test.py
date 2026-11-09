import numpy as np

print(np.__version__)

# Numpy is used for the memory stores arrays and all, mathematical calculation 
# Creating array in numpy 
"""
import numpy as np arr = np.arange(10)
"""
# usual storing
"""
nums = [list(range(10))]
"""

"""
nums = list(range(1_000_000))

total = 0
for n in nums:
total =total+n
print(total)

"""

"""
num = [list(range(10))]
print(num)

arr = np.arange(10)
print(arr)
"""

"""
t = time.time()
sum(nums)
print("list :", time.time()-t0)

"""

"""
nums= list(range(1_000_000))
arr = np.arange(1_000_000)

t0 = time.time()
sum(nums)
print("list :", time.time()-t0)
t0 = time.time()
arr.sum()
print("numpy:", time.time()-t0)
"""

"""
import numpy as np

a = np.array ([2, 4, 6, 8])
b = np. zeros (5) I
c = np.ones((2, 3))
d = np.arange(0, 10, 2)
e = np.linspace(0, 1, 5)

# from a list
# [Θ. Θ. Θ. Θ. 0.]
# 2 rows, 3 columns of 1.0
# [0 2 4 6 8]
# 5 evenly spaced, 0 to 1

"""

"""
Comman libraries in numpy 
np.array()
np.zeros()
np.ones()
np.random
np.linalg
np.mean()
np.sum()
np.max()

"""
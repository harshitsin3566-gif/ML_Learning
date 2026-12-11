import pandas as pd

# To make series in pandas we use method named Series()
s = pd.Series([10,20,30,40])
print(s)

# Output we have is 
"""
0    10
1    20
2    30
3    40
dtype: int64
"""
print('________________')

# Now these numbers 0123 are indexes we can also change index names
ss = pd.Series([10,20,30,40],index=['Rajeev','Nidhi','Lokesh','Rahul'])
print(ss)

'''
Note when we define self indexes then the indexing 0123 is removed and we can not print via s[0] we must use s["Rajeev"]
'''

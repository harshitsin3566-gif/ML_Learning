'''

Question1
Create a NumPy array containing numbers from 10 to 60 with a step of 10.
1. Print its shape and data type.
2. Reshape it into 2 rows and 3 columns.
3. Convert it into a Pandas DataFrame with columns A, B, C.
4. Print the second row using iloc.
'''

import numpy as np
import pandas as pd

a = np.arange(10, 61, 10)
print(a)

# 1. Print shape and data type
print(a.shape)
print(a.dtype)

# 2. Reshape into 2 rows and 3 columns (assign back to `a`)
a = a.reshape(2, 3)
print(a)

# 3. Convert into a Pandas DataFrame with columns A, B, C
data = pd.DataFrame(a, columns=['A', 'B', 'C'])
print(data)

# 4. Print the second row using iloc
print(data.iloc[1])

'''
Question 2
Consider the following dataframe
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Rohit', 'Karan', 'Priya'],
    'Marks': [85, 60, 92, 45, 78],
    'Hours': [7, 4, 8, 3, 6],
    'Branch': ['CSE', 'ECE', 'CSE', 'IT', 'ECE']
}

df = pd.DataFrame(data)


Perform the following:
1. Find students who scored above 70.
2. Find students who scored above 70 AND studied more than 5 hours.
3. Display only their Name and Marks.
4. Find students belonging to either CSE or ECE using isin().
5. Count the number of students satisfying condition 
'''
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Rohit', 'Karan', 'Priya'],
    'Marks': [85, 60, 92, 45, 78],
    'Hours': [7, 4, 8, 3, 6],
    'Branch': ['CSE', 'ECE', 'CSE', 'IT', 'ECE']
}

df = pd.DataFrame(data)
print(df)

result1 = df[df['Marks']>70]
print(result1)

result2 = df[(df['Marks']>70) & (df['Hours']>5)]
print(result2)


# Here loc expect this .loc[rows, columns] so : for rows and then columns we want
print(result2.loc[:'Name', 'Marks'])
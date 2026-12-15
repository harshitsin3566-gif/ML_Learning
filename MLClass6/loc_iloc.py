#for loc we use strings or name of column as index 
#for iloc we use integers as index   

import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Rohit', 'Karan'],
    'Age': [20, 21, 19, 22],
    'Marks': [85, 90, 78, 95]
}

df = pd.DataFrame(data, index=['a', 'b', 'c', 'd'])

print(df)


'''______________Examples of loc________________'''
# Select a particular row
print(df.loc['b'])

# Select a particular value
print(df.loc['b', 'Age'])

# Select multiple rows
df.loc['a':'c']

# Select specific columns
df.loc[:, ['Name', 'Marks']]

'''______________Eamples of iloc__________________'''
# Select first row
df.iloc[0]

# Select a particular value
df.iloc[1, 1]

# Select multiple rows
df.iloc[0:3]


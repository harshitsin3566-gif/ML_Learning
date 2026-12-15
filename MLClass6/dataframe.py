import pandas as pd


# Below is actually a dictionary as it is in key and value form  
df = pd.DataFrame({
    "name":     ["Aarav","Priya","Rohit","Isha"],
    "brsnch":   ["CSE","IT","CSE","ECE"],
    "marks":    [85,72,90,64],
})
print(df)

print('------------------------------')
# Other way to creat is create a dictionary alone and then connect it through the DataFrame method
stu=({
    "name":     ["Isha","Priya","Rohit","Aarav"],
    "brsnch":   ["CSE","IT","CSE","ECE"],
    "marks":    [85,72,90,64],
})

df = pd.DataFrame(stu)
print(df)
print(df.shape)
print(df.dtypes)
print("-----------------------------------------------------------------")

#______________________________Reading a CSV file____________________________

# Ho yeh rha h ki read.csv csv me se datalega aur a me store krdega 
a=pd.read_csv("Students.csv")
print(a)
print("-----------------------------------")

# If you want to see the top 5 data only
print(a.head()) #Default is 5 so no need to insert any value
print("-----------------------------------")

print(a.head(10))
print("-----------------------------------")

#   For bottom use tail()
print(a.tail())
print("-----------------------------------")

#To check the complete information of the Data we use this it tells many things 
print(a.info())
#Ouput
'''
<class 'pandas.DataFrame'>
RangeIndex: 300 entries, 0 to 299
Data columns (total 6 columns):
 #   Column  Non-Null Count  Dtype
---  ------  --------------  -----
 0   name    300 non-null    str  
 1   age     300 non-null    int64
 2   marks   300 non-null    int64
 3   status  300 non-null    str  
 4   city    300 non-null    str  
 5   grade   300 non-null    str  
dtypes: int64(2), str(4)
memory usage: 19.1 KB
None
'''

#Now for all the numeric column we can perform certain mathematics here it is how 
print(a.describe())
'''
---------------OUTPUT---------------
              age       marks
count  300.000000  300.000000
mean    21.183333   71.683333
std      1.219842   18.190272
min     19.000000   38.000000
25%     20.000000   56.750000
50%     21.000000   75.000000
75%     22.000000   86.250000
max     24.000000   99.000000
'''
print("----------------------------")

# Getting a column we do is pass the column name under the DataFrame as index 
print(a["name"])

# If two columns nikalne h toh we just can't write as , and then other we have to pass as whole list so 
print(a[["name","age"]])


# _________________Gettting at rows___________________
'''
df.loc[0]       #row by label     (This uses the indexes)
df.iloc[0]      #row by position  (This uses python lists)
'''

print(a.loc[0])
print(a.iloc[0])

#for loc we use strings or name of column as index 
#for iloc we use integers as index   



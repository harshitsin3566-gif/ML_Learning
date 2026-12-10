import pandas as pd

df = pd.read_csv("Student_raw.csv")     #df is a dataframe

# Series ---- one single column of that table, with its label attached 
df["hours_studied"]                     #This is a series 
import pandas as pd

d = pd.read_csv("Students.csv")

print(d.shape)
print(d.head(3))

toppers = d[d["grade"]=="A"]
print(toppers)
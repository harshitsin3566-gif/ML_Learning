import pandas as pd
from sklearn.linear_model import LinearRegression 

orders= pd.read_csv("delivery.csv")

# Checking infos about the data 
''' print(data.head())
    print(data.info())'''

# Now we have to choose which regressin ML Model we should use for this food_delivery_time_predictor and that would be LINEAR REGRESSION 
# There are many other models like rigde regression, lasso regression, decision tree, random forest, gradient boosting regression etc

X = orders[["distance_km"]]  # this will store the column in series form 
# The double bracket used so that we will get 2-Dimensional DataFrame 

y = orders["delivery_minutes"]
# This will return Series 

"""
X is what we know 
y is what we want
"""

model = LinearRegression()  # We here have built the model
model.fit(X,y)              # Here we have trained the model 
"""
THE ML WAY — I write NO rule.
I hand the data to the machine and it finds the rule by itself.
"""

import pandas as pd
from sklearn.linear_model import LogisticRegression

from sklearn.model_selection import train_test_split

students = pd.read_csv("students.csv")

X = students[["hours_studied", "attendance", "prev_marks"]]   # the questions
y = students["passed"]                                        # the answers

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)          # <-- this one line IS the learning

correct = (model.predict(X_test) == y_test).sum()

print("Students checked :", len(students))
print("Model got right  :", correct)
print("Accuracy         :", round(correct / len(students) * 100, 1), "%")

print()
# print("I never wrote a rule. Look what it figured out on its own:")
# for name, weight in zip(X.columns, model.coef_[0]):
#     print(f"   {name:<15} importance = {weight:+.3f}")

one = pd.DataFrame([[8.0,90,70]], columns=X.columns)
print(model.predict(one))
print(model.predict_proba(one))
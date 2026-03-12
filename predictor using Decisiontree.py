import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")


data = {
    "Income" : [25000, 40000, 50000, 60000, 30000, 70000, 80000, 20000],
    "CreditScore" : [600, 650, 700, 750 ,620, 720, 800, 580],
    "LoanApproved" : [0, 0, 1, 1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)
print(df)

x = df[["Income","CreditScore"]]
y = df["LoanApproved"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(x_train, y_train)

predictions = model.predict(x_test)
print(predictions)

accuracy = accuracy_score(y_test, predictions)
print("Accuracy :", accuracy)

new_applicant = [[55000, 720]]

result = model.predict(new_applicant)

if result[0] == 1:
    print("Loan Approved")
else:
    print("Loan Rejected")

plt.figure(figsize=(10,6))
plot_tree(model, feature_names=["Income", "CreditScore"], filled=True)
plt.savefig("decision_tree.png")


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data = {
    "Income" : [25000,40000,50000,60000,30000,70000,80000,20000],
    "CreditScore" : [600,650,700,750,620,720,800,580],
    "LoanApproved" : [0,0,1,1,0,1,1,0]
}

df = pd.DataFrame(data)

x = df[["Income","CreditScore"]]
y = df["LoanApproved"]

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)

model = RandomForestClassifier()
model.fit(x_train,y_train)

pred = model.predict(x_test)

print("Accuracy :",accuracy_score(y_test,pred))

print("\n Feature Importance:")
importance = model.feature_importances_

for i,v in enumerate(importance):
    print(x.columns[i],":",v)

new_person = pd.DataFrame({
    "Income":[55000],
    "CreditScore":[720]
})

result = model.predict(new_person)

if result[0] == 1:
    print("Loan Approved")
else:
    print("Loan Rejected")
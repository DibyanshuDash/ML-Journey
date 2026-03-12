import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler

students = 200

data = {
    "Maths":np.random.randint(50, 100, students),
    "Science":np.random.randint(50, 100, students),
    "English":np.random.randint(50, 100, students),
}

df = pd.DataFrame(data)

df["Result"]=df.apply(
    lambda row: 1 if (row["Maths"] > 60 and row["Science"] >= 60 and row["English"] >= 60)else 0,
    axis=1
)

x = df[["Maths","Science","English"]]
y = df["Result"]

scaler = StandardScaler()



X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train,y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)

new_student = pd.DataFrame(
    [[62, 80, 80]],
    columns=["Maths", "Science", "English"]
)

new_student_scaled = scaler.transform(new_student)

prediction = model.predict(new_student_scaled)  # Math, Science, English

if prediction[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")
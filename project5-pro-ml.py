import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.pipeline import Pipeline

students = 500

data = {
    "Maths": np.random.normal(70, 15, students).astype(int),
    "Science": np.random.normal(65, 20, students).astype(int),
    "English": np.random.normal(75, 10, students).astype(int)
}

df = pd.DataFrame(data)
df = df.clip(0, 100)

df["Total"] = df["Maths"] + df["Science"] + df["English"]

df["Result"] = df["Total"].apply(lambda x: 1 if x >= 180 else 0)

x=df[["Maths", "Science", "English"]]
y=df["Result"]

X_train, X_test, y_train, y_test = train_test_split(
    x,y,test_size=0.2,random_state=42
)

pipeline = Pipeline([("model", LogisticRegression())])
pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:\n", cm)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

new_student = pd.DataFrame(
    [[72, 68, 80]],
    columns=["Maths", "Science", "English"]
)

prediction = pipeline.predict(new_student)
probability = pipeline.predict_proba(new_student)

print("Prediction:", "PASS" if prediction[0] == 1 else "FAIL")
print("Probability:", probability)
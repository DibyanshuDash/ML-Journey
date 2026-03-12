import numpy as np
import pandas as pd

students = 100

data = {
    "Student_ID": range(1, students + 1),
    "Math":np.random.randint(50,100,students),
    "Science":np.random.randint(50,100, students),
    "English":np.random.randint(50,100, students)
}

df = pd.DataFrame(data)

df["Total"]=df["Math"] + df["Science"] + df["English"]

df["Average"]=df["Total"]/3

df["Result"] = df.apply(
    lambda row: "Pass" if (row["Math"] >= 60 and row["Science"] >= 60 and row["English"] >= 60) else "Fail",
    axis=1
)

sorted_df = df.sort_values(by="Total",ascending=False)
print("\n Top 5 Students:")
print(sorted_df.head())

df["Grades"] = df.apply(
    lambda row: "A" if (row["Average"] > 90) else "B" if (89 > row["Average"] > 75 ) else "C" if (60 > row["Average"] > 74) else "D",
    axis=1
)
                              

print(df.head())
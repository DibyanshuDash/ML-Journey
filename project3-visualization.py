import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

students = 100

data = {
    "Student_ID": range(1, students + 1),
    "Math": np.random.randint(50, 100, students),
    "Science": np.random.randint(50, 100, students),
    "English": np.random.randint(50, 100, students)
}

df = pd.DataFrame(data)

df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Average"] = df["Total"] / 3

df["Result"] = df.apply(
    lambda row: "Pass" if (row["Math"] >= 60 and row["Science"] >= 60 and row["English"] >= 60) else "Fail",
    axis=1
)

#plt.hist(df["Average"], bins=10)
#plt.title("Average Mark Distribution")
#plt.xlabel("Average Marks")
#plt.ylabel("Number of Students")
#plt.savefig("my_histogram.png")
#print("Graph saved as my_histogram.png in your folder!")

Subject_means= [ df["Math"].mean(),df["Science"].mean(),df["English"].mean()]

subjects = ["Math", "Science", "English"]

#plt.bar(subjects , Subject_means)
#plt.title("Subject Average Comparison")
#plt.ylabel("Average Marks")
#plt.savefig("my_histogram.png")
#print("Graph saved as my_histogram.png in your folder!")

result_counts = df["Result"].value_counts()

#plt.pie(result_counts , labels=result_counts.index, autopct="%1.1f%%")
#plt.title("Pass vs Fail Percentage")
#plt.savefig("my_histogram.png")
#print("Graph is saved as in your Folder")

top_students = df.sort_values(by="Total", ascending= False).head(10)

plt.bar(top_students["Student_ID"], top_students["Total"])
plt.title("Top 10 Students by Total Marks")
plt.xlabel("Student ID")
plt.ylabel("Total Marks")

plt.grid(True)
#plt.figure(figsize=(8,5))
#plt.bar(subjects , Subject_means, color=["red","green","blue"])
plt.savefig("my_Bar.png")
print("Fuck the Graph")
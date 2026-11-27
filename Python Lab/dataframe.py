import pandas as pd

data = {
    "Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
    "Quiz": [18, 12, 16, 9, 15],
    "Midterm": [25, 19, 28, 15, 22],
    "Final": [45, 31, 40, 25, 38]
}

# (a) Create and display the DataFrame
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

# (b) Add the Total column
df["Total"] = df["Quiz"] + df["Midterm"] + df["Final"]

# (c) Add the Average column
df["Average"] = df["Total"] / 3

# (d) Add the Status column
df["Status"] = "Fail"
df.loc[df["Total"] >= 50, "Status"] = "Pass"

# (e) Display only the students who passed
print("\nStudents who passed:")
print(df[df["Status"] == "Pass"])

# (f) Sort by Total from highest to lowest
df = df.sort_values(by="Total", ascending=False)

print("\nSorted DataFrame:")
print(df)

# (g) Export the completed DataFrame without the index
df.to_excel("student_results.xlsx", index=False)
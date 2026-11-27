from pathlib import Path

import pandas as pd

# Find the folder where question10.py is saved
folder = Path(__file__).resolve().parent

# (a) Read the Excel file and display the first five rows
df = pd.read_excel(folder / "employee_data.xlsx")
print("First five rows:")
print(df.head())

# (b) Show how many values are missing in each column
print("\nMissing values:")
print(df.isna().sum())

# (c) Fill missing Department values
df["Department"] = df["Department"].fillna("Unknown")

# (d) Fill missing numbers with the mean of their own column
for column in ["Age", "Salary", "Experience"]:
    df[column] = df[column].fillna(df[column].mean())

# (e) Create the Salary_Level column
def salary_level(salary):
    if salary >= 60000:
        return "High"
    elif salary >= 40000:
        return "Medium"
    else:
        return "Low"

df["Salary_Level"] = df["Salary"].apply(salary_level)

# (f) Remove completely duplicated rows
df = df.drop_duplicates()

# (g) Export the cleaned data without the index
output_file = folder / "cleaned_employee_data.xlsx"
df.to_excel(output_file, index=False)

print(f"\nCleaned data saved to {output_file}")
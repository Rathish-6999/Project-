import pandas as pd

# Load employees.csv
df = pd.read_csv("employees.csv")

# Display first 5 rows
print("First 5 Employees:")
print(df.head())

# Display DataFrame information
print("\nDataFrame Information:")
df.info()

# Display statistical description
print("\nStatistical Description:")
print(df.describe())

# Select name column
print("\nEmployee Names:")
print(df["name"])

# Select name and salary columns
print("\nNames and Salaries:")
print(df[["name", "salary"]])

# Using loc[] to get Chennai employees
print("\nChennai Employees:")
chennai = df.loc[df["city"] == "Chennai", "name"]
print(", ".join(chennai))

# Using iloc[] to get first 3 rows and columns 1 to 2
print("\nFirst 3 Rows and Columns 1 to 2:")
print(df.iloc[0:3, 1:3])

# Filter employees with salary above 50000
high_salary = df[df["salary"] > 50000]
print("\nEmployees with Salary Above 50000:")
print(high_salary)
print("Salary above 50000:", len(high_salary), "employees")

# Filter IT department employees
it_employees = df[df["department"] == "IT"]
print("\nIT Department Employees:")
print(it_employees)
print("IT department:", len(it_employees), "employees")

import pandas as pd
# 1. Load the original dataset
df = pd.read_csv("employees_dirty.csv")
# Create a copy for the before summary
before = df.copy()
# 2. Before cleaning summary
before_rows = len(df)
before_missing = df.isna().sum().sum()
before_duplicates = df.duplicated().sum()
print("BEFORE CLEANING")
print("Rows:", before_rows)
print("Missing values:", before_missing)
print("Duplicates:", before_duplicates)
# 3. Fix data types
df["id"] = pd.to_numeric(df["id"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df["joining_date"] = pd.to_datetime(
    df["joining_date"], errors="coerce"
)
# 4. Standardise text
df["name"] = df["name"].str.strip().str.title()
df["department"] = df["department"].str.strip().str.upper()
df["city"] = df["city"].str.strip().str.title()
# 5. Handle missing values with reasons
# ID: Remove rows if ID is missing because it is essential
# for identifying an employee.
df = df.dropna(subset=["id"])
df["id"] = df["id"].astype(int)
# Name: Do not invent employee names.
# Leave missing names as they are and flag them.
df["name_missing"] = df["name"].isna()
# Department: Fill missing values with mode because
# it is a categorical column.
if df["department"].notna().any():
    df["department"] = df["department"].fillna(
        df["department"].mode()[0]
    )
# Salary: Fill missing values with median because
# salary is numeric and median is less affected by outliers.
df["salary"] = df["salary"].fillna(df["salary"].median())
# City: Fill missing values with mode because
# it is a categorical column.
if df["city"].notna().any():
    df["city"] = df["city"].fillna(df["city"].mode()[0])
# Joining date: Do not guess unknown dates.
# Leave missing dates and flag them.
df["joining_date_missing"] = df["joining_date"].isna()
# 6. Remove duplicate records
df = df.drop_duplicates(subset=[
    "name",
    "department",
    "salary",
    "city",
    "joining_date"
])
# 7. Detect outliers using the IQR method
Q1 = df["salary"].quantile(0.25)
Q3 = df["salary"].quantile(0.75)
IQR = Q3 - Q1
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
# Flag outliers instead of deleting them
df["salary_outlier"] = (
    (df["salary"] < lower_limit) |
    (df["salary"] > upper_limit)
)
print("\nOUTLIER DETECTION")
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)
print("Outliers detected:")
print(df[df["salary_outlier"]][["name", "salary"]])
# 8. Before and after summary
after_rows = len(df)
after_missing = df.isna().sum().sum()
after_duplicates = df.duplicated().sum()
summary = pd.DataFrame({
    "Measure": ["Rows", "Missing values", "Duplicates"],
    "Before Cleaning": [
        before_rows,
        before_missing,
        before_duplicates
    ],
    "After Cleaning": [
        after_rows,
        after_missing,
        after_duplicates
    ]
})
print("\nBEFORE AND AFTER CLEANING SUMMARY")
print(summary.to_string(index=False))
# 9. Save the cleaned dataset
df.to_csv("clean_data.csv", index=False)
print("\nCleaned dataset saved successfully as clean_data.csv")
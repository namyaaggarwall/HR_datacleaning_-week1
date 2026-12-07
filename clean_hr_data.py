# WEEK 1: HR DATA CLEANING
# This script uses basic Python and Pandas commands.

# Step 1: Import pandas
import pandas as pd

# Step 2: Load the Kaggle dataset
df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Step 3: Display the first 5 records
print(df.head())

# Step 4: Check dataset information
print(df.info())

# Step 5: Check missing values
print(df.isnull().sum())

# Step 6: Check duplicate records
print("Duplicate records:", df.duplicated().sum())

# Step 7: Remove extra spaces from text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Step 8: Standardize capitalization in selected text columns
df["Gender"] = df["Gender"].str.title()
df["Attrition"] = df["Attrition"].str.title()
df["Department"] = df["Department"].str.title()

# Step 9: Remove duplicate records
df = df.drop_duplicates()

# Step 10: Remove columns that contain only one unique value
for col in df.columns:
    if df[col].nunique() == 1:
        df = df.drop(columns=[col])

# Step 11: Check missing values and duplicates again
print("Missing values after cleaning:", df.isnull().sum().sum())
print("Duplicates after cleaning:", df.duplicated().sum())

# Step 12: Display the final dataset size and summary statistics
print("Final dataset shape:", df.shape)
print(df.describe())

# Step 13: Save the cleaned dataset as an Excel file
df.to_excel("HR_Employee_Attrition_Cleaned.xlsx", index=False)

print("Data cleaning completed successfully!")

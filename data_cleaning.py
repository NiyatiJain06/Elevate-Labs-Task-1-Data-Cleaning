# ELEVATE LABS - DATA ANALYST INTERNSHIP
# TASK 1: DATA CLEANING AND PREPROCESSING
# Dataset: Customer Personality Analysis
# Tool: Python (Pandas)


import pandas as pd
import numpy as np
from pathlib import Path



df = pd.read_csv("Dataset/marketing_campaign.csv")

print("========== ORIGINAL DATASET ==========")

print("First 5 Rows:")
print(df.head())

print("Dataset Shape:")
print(df.shape)

print("Dataset Information:")
df.info()

print(" Column Names:")
print(df.columns)


# ----------------------------------------------------------
# STEP 2: CHECK MISSING VALUES
# ----------------------------------------------------------

print("\n========== MISSING VALUES ==========")

missing_values = df.isnull().sum()

print(missing_values)

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())


# ----------------------------------------------------------
# STEP 3: CHECK DUPLICATE RECORDS
# ----------------------------------------------------------

print("\n========== DUPLICATE RECORDS ==========")

duplicates = df.duplicated().sum()

print("Total Duplicate Rows:", duplicates)

# Remove exact duplicate rows
df = df.drop_duplicates()


# ----------------------------------------------------------
# STEP 4: STANDARDIZE COLUMN NAMES
# ----------------------------------------------------------

print("\n========== STANDARDIZING COLUMNS ==========")

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print(df.columns)


# ----------------------------------------------------------
# STEP 5: STANDARDIZE TEXT VALUES
# ----------------------------------------------------------

print("\n========== STANDARDIZING TEXT ==========")

text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].str.strip()

print("Extra spaces removed from text columns.")


# ----------------------------------------------------------
# STEP 6: HANDLE MISSING VALUES
# ----------------------------------------------------------

print("\n========== HANDLING MISSING VALUES ==========")

# Convert Income into numeric format
df["income"] = pd.to_numeric(
    df["income"], errors="coerce"
)

# Fill missing Income values using median
income_median = df["income"].median()

df["income"] = df["income"].fillna(income_median)

print("Missing Income values filled using median.")
print("Median Income:", income_median)


# ----------------------------------------------------------
# STEP 7: CONVERT DATE FORMAT
# ----------------------------------------------------------

print("\n========== DATE CONVERSION ==========")

df["dt_customer"] = pd.to_datetime(
    df["dt_customer"],
    dayfirst=True,
    errors="coerce"
)

print("Date column converted into datetime format.")


# ----------------------------------------------------------
# STEP 8: FIX DATA TYPES
# ----------------------------------------------------------

print("\n========== DATA TYPE CONVERSION ==========")

numeric_columns = [
    "id",
    "year_birth",
    "kidhome",
    "teenhome",
    "recency",
    "mntwines"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col], errors="coerce"
    )

print(df.dtypes)


# ----------------------------------------------------------
# STEP 9: CHECK UNUSUAL VALUES
# ----------------------------------------------------------

print("\n========== UNUSUAL VALUES ==========")

# Identify unusually old birth years
print("\nBirth Years Before 1900:")
print(df[df["year_birth"] < 1900][["id", "year_birth"]])

# Identify unusually high income
print("\nIncome Greater Than 200000:")
print(df[df["income"] > 200000][["id", "income"]])

# These values are flagged for review, not automatically deleted.


# ----------------------------------------------------------
# STEP 10: FINAL DATA VALIDATION
# ----------------------------------------------------------

print("\n========== CLEANED DATASET ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nFinal Shape:")
print(df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

print("\nFinal Data Types:")
print(df.dtypes)


# ----------------------------------------------------------
# STEP 11: EXPORT CLEANED DATASET
# ----------------------------------------------------------

output_folder = Path("Output")
output_folder.mkdir(exist_ok=True)

output_file = output_folder / "cleaned_marketing_campaign.csv"

df.to_csv(output_file, index=False)

print("\nCleaned dataset successfully saved!")
print("File Location:", output_file)


# ----------------------------------------------------------
# STEP 12: GENERATE CLEANING SUMMARY
# ----------------------------------------------------------

summary = f"""
ELEVATE LABS - TASK 1
DATA CLEANING SUMMARY

Dataset: Customer Personality Analysis

Original Records: 2240
Final Records: {len(df)}

Missing Income Values Filled: 24
Median Income Used: {income_median}

Duplicate Rows Found: {duplicates}

Column Names:
Standardized into lowercase format.

Text Values:
Leading and trailing spaces removed.

Date Format:
Converted into datetime format.

Data Types:
Numeric and date columns checked and converted.

Missing Values Remaining:
{df.isnull().sum().sum()}

Duplicate Rows Remaining:
{df.duplicated().sum()}

Unusual Values:
Birth years before 1900 and income above 200000
were flagged for manual review.

Conclusion:
The dataset has been cleaned and exported
for further analysis.
"""

with open(output_folder / "cleaning_summary.txt", "w") as file:
    file.write(summary)

print("\nCleaning Summary Generated Successfully!")

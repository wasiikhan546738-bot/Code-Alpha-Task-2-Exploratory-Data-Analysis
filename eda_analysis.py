import os
import pandas as pd
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "Data")
OUT_DIR = os.path.join(HERE, "Outputs")
os.makedirs(OUT_DIR, exist_ok=True)

# For analysis of your actual CodeAlpha Task 1 work, copy
# CodeAlpha_Web_Scraping_Dataset.csv into Data/. It will be used automatically.
real_file = os.path.join(DATA_DIR, "CodeAlpha_Web_Scraping_Dataset.csv")
sample_file = os.path.join(DATA_DIR, "sample_books_dataset.csv")
data_file = real_file if os.path.exists(real_file) else sample_file
df = pd.read_csv(data_file)

print("DATA SOURCE:", os.path.basename(data_file))
print("\\n1. First five rows\\n", df.head())
print("\\n2. Dataset shape:", df.shape)
print("\\n3. Column names:", list(df.columns))
print("\\n4. Data types\\n", df.dtypes)
print("\\n5. Dataset information")
df.info()
print("\\n6. Descriptive statistics\\n", df.describe(include="all").T)
print("\\n7. Missing values\\n", df.isnull().sum())
print("\\n8. Duplicate rows:", df.duplicated().sum())

if "Price" in df.columns:
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    print("\\n9. Price summary\\n", df["Price"].describe())
    print("Average price:", round(df["Price"].mean(), 2))
    print("Median price:", round(df["Price"].median(), 2))
if "Rating" in df.columns:
    print("\\n10. Rating counts\\n", df["Rating"].value_counts())

# Identify possible anomalies using the IQR rule for numeric columns.
numeric = df.select_dtypes(include="number")
for col in numeric.columns:
    q1, q3 = numeric[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    outliers = df[(df[col] < q1 - 1.5*iqr) | (df[col] > q3 + 1.5*iqr)]
    print(f"Potential outliers in {col}: {len(outliers)}")

# Export a concise EDA report.
with open(os.path.join(OUT_DIR, "EDA_Summary.txt"), "w", encoding="utf-8") as f:
    f.write(f"Dataset: {os.path.basename(data_file)}\\nRows: {df.shape[0]}\\nColumns: {df.shape[1]}\\n")
    f.write("\\nMissing values:\\n" + df.isnull().sum().to_string())
    f.write("\\n\\nDuplicate rows: " + str(df.duplicated().sum()))
    if "Price" in df.columns:
        f.write("\\n\\nPrice statistics:\\n" + df["Price"].describe().to_string())
print("Task 2 completed.")

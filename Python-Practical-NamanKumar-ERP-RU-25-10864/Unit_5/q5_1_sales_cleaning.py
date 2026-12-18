# Name: Naman Kumar
# Roll Number: ERP-RU-25-10864
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 102, 105],
    "Date": pd.date_range("2026-01-01", periods=15).tolist() + [pd.Timestamp("2026-01-02"), pd.Timestamp("2026-01-05")],
    "Region": ["North", "South", "East", "West", np.nan, "North", "South", "East", "West", "North", "South", "East", "West", "North", "South", "South", np.nan],
    "Category": ["Tech", "Office", "Tech", "Furniture", "Tech", "Office", "Furniture", "Tech", "Office", "Furniture", "Tech", "Office", "Furniture", "Tech", "Office", "Office", "Tech"],
    "Product": [f"P{i}" for i in range(1, 16)] + ["P2", "P5"],
    "Units_Sold": [2, 5, np.nan, 1, 4, 3, 2, 6, 4, np.nan, 3, 5, 2, 4, 1, 5, 4],
    "Unit_Price": [500, 120, 800, 1500, 450, 100, 1200, 750, 130, 1100, 600, 95, 1400, 520, 110, 120, 450],
}

df = pd.DataFrame(data)
print("Original Shape:", df.shape)

# Remove duplicates
df = df.drop_duplicates().copy()

# Impute missing values
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())

# Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Shape:", df.shape)
print("\nHigh-Value Orders (Total_Sales > 2000):")
print(df.loc[df["Total_Sales"] > 2000, ["Order_ID", "Region", "Category", "Total_Sales"]])

print("\nFirst 3 Rows (iloc):")
print(df.iloc[:3, :5])

print("\nSummary by Region & Category:")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescriptive Statistics:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

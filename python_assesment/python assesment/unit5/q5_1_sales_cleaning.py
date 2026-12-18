# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
n = 16
df = pd.DataFrame({
    "Order_ID": range(1001, 1001 + n),
    "Date": pd.date_range("2025-01-01", periods=n, freq="3D"),
    "Region": rng.choice(["North", "South", "East", "West"], n),
    "Category": rng.choice(["Electronics", "Clothing", "Grocery"], n),
    "Product": rng.choice(["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Oil"], n),
    "Units_Sold": rng.integers(1, 20, n).astype(float),
    "Unit_Price": rng.integers(100, 5000, n).astype(float),
})
# Inject NaNs and 2 duplicate rows
df.loc[[2, 7], "Units_Sold"] = np.nan
df.loc[4, "Unit_Price"] = np.nan
df.loc[9, "Region"] = np.nan
df.loc[11, "Category"] = np.nan
df = pd.concat([df, df.iloc[[0, 5]]], ignore_index=True)

print("RAW DATA shape:", df.shape, "| duplicates:", df.duplicated().sum())
print("Missing values:\n", df.isna().sum())

# Clean
df = df.drop_duplicates().reset_index(drop=True)
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("\nAfter cleaning:", df.shape, "| missing:", int(df.isna().sum().sum()))

# Series arithmetic with index alignment
units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
bonus = pd.Series({1001: 5, 1003: 10, 9999: 1})          # partial index
print("\nAlignment demo (units + bonus, mismatched labels -> NaN):\n", (units + bonus).head(4))
print("With fill_value=0:\n", units.add(bonus, fill_value=0).head(4))
df["Total_Sales"] = (units * price).values              # aligned on Order_ID

# loc / iloc filtering
print("\nHigh-value orders (loc):\n", df.loc[df["Total_Sales"] > 20000, ["Order_ID", "Region", "Total_Sales"]])
print("\nFirst 3 rows, cols 0-3 (iloc):\n", df.iloc[:3, :4])

# Grouped summaries
for key in ("Region", "Category"):
    print(f"\nSales by {key}:\n", df.groupby(key)["Total_Sales"].agg(["sum", "mean", "count"]).round(2))
print("\nDescribe:\n", df.describe().round(2))
df.to_csv("clean_sales.csv", index=False)

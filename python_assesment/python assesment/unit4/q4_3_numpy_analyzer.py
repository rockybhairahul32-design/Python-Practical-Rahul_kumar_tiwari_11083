# NumPy Numerical Sales Matrix Analyzer
import numpy as np

rng = np.random.default_rng(42)
flat = rng.integers(100, 1000, size=120).astype(float)
flat[[5, 47, 90]] = -1                       # inject invalid values
data = flat.reshape(30, 4)                   # 30 days x 4 stores
weekly = flat.reshape(3, 10, 4)              # 3 blocks of 10 days
stores = ["Store A", "Store B", "Store C", "Store D"]

valid = np.where(data < 0, np.nan, data)
print("Shape:", data.shape, "| Weekly view shape:", weekly.shape)

# Replace invalid values with the column (store) median
medians = np.nanmedian(valid, axis=0)
clean = np.where(data < 0, medians, data)
print("Invalid values replaced:", int((data < 0).sum()), "| Column medians:", medians)

print("\nColumn-wise (per store):")
print(" Sum :", clean.sum(axis=0))
print(" Mean:", clean.mean(axis=0).round(2))
print(" Std :", clean.std(axis=0).round(2))
print(" Best day (argmax):", clean.argmax(axis=0) + 1)
print("Row-wise (per day) first 5 totals:", clean.sum(axis=1)[:5])

print("\nSlices:")
print(" Days 1-7, Store B:", clean[:7, 1])
print(" Block 2 (days 11-20) mean per store:", weekly[1].mean(axis=0).round(2))

p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile = {p90:.2f} | outliers ({outliers.size}):", np.sort(outliers))

# Broadcasting
share = clean / clean.sum(axis=1, keepdims=True) * 100       # % share per store each day
with_tax = clean * 1.18                                       # scalar broadcast (GST)
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0) # per-column normalization
print("\nDay 1 % share:", share[0].round(2))
print("Day 1 with 18% tax:", with_tax[0].round(2))
print("Normalized mean (~0):", normalized.mean(axis=0).round(6))

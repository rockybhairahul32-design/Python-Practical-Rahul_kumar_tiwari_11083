# Executive Business Analytics Dashboard (2x2 subplots, OO API)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(5)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = rng.integers(80, 160, 12) * 1000
expenses = (revenue * rng.uniform(0.55, 0.85, 12)).astype(int)
ad_spend = rng.integers(5, 25, 12) * 1000
profit = revenue - expenses
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses, "AdSpend": ad_spend, "Profit": profit})
categories = {"Electronics": 420, "Clothing": 310, "Grocery": 520, "Home": 260, "Toys": 150}
order_values = rng.normal(1200, 350, 500).clip(100)

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard - 2025", fontsize=18, fontweight="bold")

ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", color="#2980b9", label="Revenue")
ax.plot(df["Month"], df["Expenses"], marker="s", color="#e74c3c", linestyle="--", label="Expenses")
ax.set(title="Monthly Revenue vs Expenses", xlabel="Month", ylabel="Amount (Rs.)")
ax.yaxis.set_major_formatter(lambda x, _: f"{x / 1000:.0f}K")
ax.legend()

ax = axes[0, 1]
sc = ax.scatter(df["AdSpend"], df["Profit"], c=df["Revenue"], cmap="viridis", s=90, edgecolor="black", label="Months")
fig.colorbar(sc, ax=ax, label="Revenue")
ax.set(title="Ad Spend vs Profit", xlabel="Ad Spend (Rs.)", ylabel="Profit (Rs.)")
ax.legend()

ax = axes[1, 0]
bars = ax.bar(list(categories), list(categories.values()), color=plt.cm.Set2.colors[:5], label="Sales (K)")
ax.bar_label(bars, padding=3)
ax.set(title="Category-wise Sales", xlabel="Category", ylabel="Sales (in thousands)")
ax.legend()

ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#8e44ad", edgecolor="white", label="Orders")
ax.axvline(order_values.mean(), color="orange", linewidth=2, label=f"Mean Rs.{order_values.mean():.0f}")
ax.set(title="Order Value Distribution", xlabel="Order value (Rs.)", ylabel="Frequency")
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=200)
print("Saved dashboard.png")
plt.show()

# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(3)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(rng.integers(35, 100, size=(24, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 25)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
df["Grade"] = pd.cut(df["Percentage"], [0, 40, 50, 60, 75, 100.1], labels=["F", "D", "C", "B", "A"], right=False)
avg = df[subjects].mean()
print("Subject averages:\n", avg.round(2))
print("\nGrade counts:\n", df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg, color=["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"], label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
fig2, ax2 = plt.subplots(figsize=(6, 6))
ax2.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax2.set_title("Grade Distribution")
ax2.legend(counts.index, title="Grade", loc="best")
fig2.savefig("pie_chart.png", dpi=300, bbox_inches="tight")

# (c) Histogram
fig3, ax3 = plt.subplots(figsize=(8, 5))
ax3.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax3.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean {df['Percentage'].mean():.1f}%")
ax3.set(title="Distribution of Overall Percentage", xlabel="Percentage", ylabel="Number of students")
ax3.grid(alpha=0.4)
ax3.legend()
fig3.savefig("histogram.png", dpi=300, bbox_inches="tight")
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
plt.show()

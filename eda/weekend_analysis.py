
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load final dataset
file_path = project_dir / "dataset" / "final_hospital_dataset.csv"

df = pd.read_csv(file_path)

print("========== WEEKEND VS WEEKDAY ANALYSIS ==========")

# Group patient counts into weekdays and weekends
df["Day_Type"] = df["Is_Weekend"].map({
    0: "Weekday",
    1: "Weekend"
})

# Calculate average patients
comparison = df.groupby("Day_Type")["Patient_Count"].mean()

# Display results
print("\nAverage Patients:")
print(comparison.round(2))

# Find which type has higher patient load
busier_type = comparison.idxmax()
highest_average = comparison.max()

print("\nHigher Patient Load:", busier_type)
print("Highest Average Patients:", round(highest_average, 2))

# Create bar chart
plt.figure(figsize=(8, 5))

comparison.plot(kind="bar")

plt.title("Average Patient Count: Weekdays vs Weekends")
plt.xlabel("Day Type")
plt.ylabel("Average Number of Patients")

plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save graph
output_file = project_dir / "eda" / "weekend_weekday_analysis.png"

plt.savefig(output_file)
plt.show()

print("\nGraph saved at:", output_file)

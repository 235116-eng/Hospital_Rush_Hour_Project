
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load final dataset
file_path = project_dir / "dataset" / "final_hospital_dataset.csv"

df = pd.read_csv(file_path)

print("========== TIME PERIOD ANALYSIS ==========")

# Calculate average patients for each time period
period_data = df.groupby("Time_Period")["Patient_Count"].mean()

# Arrange periods in correct order
period_order = ["Morning", "Midday", "Afternoon"]
period_data = period_data.reindex(period_order)

print("\nAverage Patients Per Time Period:")
print(period_data.round(2))

# Find busiest time period
busiest_period = period_data.idxmax()
highest_average = period_data.max()

print("\nBusiest Time Period:", busiest_period)
print("Highest Average Patients:", round(highest_average, 2))

# Create bar chart
plt.figure(figsize=(8, 5))

period_data.plot(kind="bar")

plt.title("Average Patient Count by Time Period")
plt.xlabel("Time Period")
plt.ylabel("Average Number of Patients")

plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save graph
output_file = project_dir / "eda" / "time_period_analysis.png"

plt.savefig(output_file)
plt.show()

print("\nGraph saved at:", output_file)

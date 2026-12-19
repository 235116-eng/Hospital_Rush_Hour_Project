
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load final dataset
file_path = project_dir / "dataset" / "final_hospital_dataset.csv"

df = pd.read_csv(file_path)

print("========== HOURLY PATIENT ANALYSIS ==========")

# Calculate average patients for each hour
hourly_data = df.groupby("Hour")["Patient_Count"].mean()

print("\nAverage Patients Per Hour:")
print(hourly_data.round(2))

# Find busiest hour
busiest_hour = hourly_data.idxmax()
highest_average = hourly_data.max()

print("\nBusiest Hour:", busiest_hour)
print("Highest Average Patients:", round(highest_average, 2))

# Create bar chart
plt.figure(figsize=(10, 5))

hourly_data.plot(kind="bar")

plt.title("Average Patient Count by Hour")
plt.xlabel("Hospital Hours")
plt.ylabel("Average Number of Patients")

plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save graph
output_file = project_dir / "eda" / "hourly_patient_analysis.png"

plt.savefig(output_file)
plt.show()

print("\nGraph saved at:", output_file)

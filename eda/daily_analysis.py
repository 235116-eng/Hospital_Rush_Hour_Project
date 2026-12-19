
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load final dataset
file_path = project_dir / "dataset" / "final_hospital_dataset.csv"

df = pd.read_csv(file_path)

print("========== DAILY PATIENT ANALYSIS ==========")

# Calculate average patients for each day
daily_data = df.groupby("Day")["Patient_Count"].mean()

# Arrange days in correct order
day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

daily_data = daily_data.reindex(day_order)

print("\nAverage Patients Per Day:")
print(daily_data.round(2))

# Find busiest day
busiest_day = daily_data.idxmax()
highest_average = daily_data.max()

print("\nBusiest Day:", busiest_day)
print("Highest Average Patients:", round(highest_average, 2))

# Create bar chart
plt.figure(figsize=(10, 5))

daily_data.plot(kind="bar")

plt.title("Average Patient Count by Day")
plt.xlabel("Day of the Week")
plt.ylabel("Average Number of Patients")

plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save graph
output_file = project_dir / "eda" / "daily_patient_analysis.png"

plt.savefig(output_file)
plt.show()

print("\nGraph saved at:", output_file)

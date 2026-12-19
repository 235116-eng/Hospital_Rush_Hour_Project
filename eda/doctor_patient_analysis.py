
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load final dataset
file_path = project_dir / "dataset" / "final_hospital_dataset.csv"

df = pd.read_csv(file_path)

print("========== DOCTORS VS PATIENT LOAD ANALYSIS ==========")

# Calculate average patients for each doctor availability level
doctor_data = df.groupby("Doctors_Available")["Patient_Count"].mean()

print("\nAverage Patients by Doctors Available:")
print(doctor_data.round(2))

# Find doctor availability level with highest average patients
busiest_doctor_level = doctor_data.idxmax()
highest_average = doctor_data.max()

print("\nHighest Average Patient Load:")
print("Doctors Available:", busiest_doctor_level)
print("Average Patients:", round(highest_average, 2))

# Calculate correlation
correlation = df["Doctors_Available"].corr(df["Patient_Count"])

print("\nCorrelation between Doctors and Patients:", round(correlation, 3))

# Create bar chart
plt.figure(figsize=(9, 5))

doctor_data.plot(kind="bar")

plt.title("Average Patient Count by Doctors Available")
plt.xlabel("Number of Doctors Available")
plt.ylabel("Average Number of Patients")

plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save graph
output_file = project_dir / "eda" / "doctor_patient_analysis.png"

plt.savefig(output_file)
plt.show()

print("\nGraph saved at:", output_file)

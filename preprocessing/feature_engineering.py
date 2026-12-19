
import pandas as pd
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load cleaned dataset
input_file = project_dir / "dataset" / "cleaned_hospital_dataset.csv"

df = pd.read_csv(input_file)

# Convert Date into datetime
df["Date"] = pd.to_datetime(df["Date"])

# Create new features

# Extract month
df["Month"] = df["Date"].dt.month

# Extract week number
df["Week_Number"] = df["Date"].dt.isocalendar().week.astype(int)

# Calculate patients per available doctor
df["Patients_Per_Doctor"] = (
    df["Patient_Count"] /
    df["Doctors_Available"].replace(0, pd.NA)
)

# Categorize hospital time periods
def get_time_period(hour):
    if hour <= 10:
        return "Morning"
    elif hour <= 12:
        return "Midday"
    else:
        return "Afternoon"

df["Time_Period"] = df["Hour"].apply(get_time_period)

# Display new features
print("========== FEATURE ENGINEERING ==========")

print("\nNew Dataset Shape:", df.shape)

print("\nNew Features:")
print(df[[
    "Month",
    "Week_Number",
    "Patients_Per_Doctor",
    "Time_Period"
]].head(10))

# Save updated dataset
output_file = project_dir / "dataset" / "feature_engineered_dataset.csv"

df.to_csv(output_file, index=False)

print("\nFeature engineering completed!")
print("Saved at:", output_file)

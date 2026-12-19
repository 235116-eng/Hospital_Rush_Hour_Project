
import pandas as pd
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load outlier-checked dataset
input_file = project_dir / "dataset" / "outlier_checked_dataset.csv"

df = pd.read_csv(input_file)

print("========== FINAL DATASET VALIDATION ==========")

# 1. Total records and columns
print("\nDataset Shape:", df.shape)

# 2. Check required columns
required_columns = [
    "Hospital",
    "Date",
    "Day",
    "Hour",
    "Patient_Count",
    "Doctors_Available",
    "Is_Weekend",
    "Rush_Level",
    "Month",
    "Week_Number",
    "Patients_Per_Doctor",
    "Time_Period",
    "Is_Outlier"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

print("\nMissing Columns:", missing_columns)

# 3. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Check duplicates
print("\nDuplicate Records:", df.duplicated().sum())

# 5. Check patient counts
print("\nPatient Count Validation:")

print("Minimum:", df["Patient_Count"].min())
print("Maximum:", df["Patient_Count"].max())

invalid_patients = (df["Patient_Count"] < 0).sum()

print("Negative Patient Counts:", invalid_patients)

# 6. Check outliers
print("\nPotential Outliers:", df["Is_Outlier"].sum())

# 7. Final status
print("\n========== VALIDATION SUMMARY ==========")

if (
    len(df) == 1260
    and len(missing_columns) == 0
    and df.duplicated().sum() == 0
    and invalid_patients == 0
):
    print("Dataset structure and basic checks passed!")
else:
    print("Some issues require investigation.")

# Save final dataset
output_file = project_dir / "dataset" / "final_hospital_dataset.csv"

df.to_csv(output_file, index=False)

print("\nFinal dataset saved successfully!")
print("File:", output_file)

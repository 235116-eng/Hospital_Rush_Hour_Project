
import pandas as pd
from pathlib import Path

# Get project directory
project_dir = Path(__file__).resolve().parent.parent

# Load original dataset
input_file = project_dir / "dataset" / "hospital_dummy_dataset.csv"

df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# Convert Date into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Convert numerical columns
numeric_columns = [
    "Hour",
    "Patient_Count",
    "Doctors_Available",
    "Is_Weekend"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="raise").astype(int)

# Convert categorical columns
categorical_columns = [
    "Hospital",
    "Day",
    "Rush_Level"
]

for column in categorical_columns:
    df[column] = df[column].astype("category")

# Check missing values after conversion
print("\nMissing Values After Preprocessing:")
print(df.isnull().sum())

# Check data types
print("\nUpdated Data Types:")
print(df.dtypes)

# Check dataset information
print("\nProcessed Dataset Shape:", df.shape)

# Save processed dataset
output_file = project_dir / "dataset" / "cleaned_hospital_dataset.csv"

df.to_csv(output_file, index=False, date_format="%Y-%m-%d")

print("\nPreprocessing Completed Successfully!")
print("Cleaned dataset saved at:", output_file)

print("\nFirst 5 Processed Records:")
print(df.head())

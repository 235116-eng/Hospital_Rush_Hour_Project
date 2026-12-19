
import pandas as pd
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load final dataset
file_path = project_dir / "dataset" / "final_hospital_dataset.csv"

df = pd.read_csv(file_path)

print("========== MACHINE LEARNING DATA PREPARATION ==========")

# Select input features (X)
X = df[
    [
        "Hour",
        "Day",
        "Is_Weekend",
        "Doctors_Available",
        "Month"
    ]
].copy()

# Select target variable (y)
y = df["Patient_Count"]

# Convert categorical Day into numerical columns
X = pd.get_dummies(X, columns=["Day"], dtype=int)

print("\nInput Features (X):")
print(X.head())

print("\nTarget Variable (y):")
print(y.head())

print("\nFeatures Shape:", X.shape)
print("Target Shape:", y.shape)

# Save prepared features and target
X.to_csv(project_dir / "machine_learning" / "X_features.csv", index=False)
y.to_csv(project_dir / "machine_learning" / "y_target.csv", index=False)

print("\nML data preparation completed!")
print("Features and target saved successfully.")

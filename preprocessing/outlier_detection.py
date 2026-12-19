
import pandas as pd
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load feature-engineered dataset
input_file = project_dir / "dataset" / "feature_engineered_dataset.csv"

df = pd.read_csv(input_file)

print("========== OUTLIER DETECTION ==========")

# Select patient count column
Q1 = df["Patient_Count"].quantile(0.25)
Q3 = df["Patient_Count"].quantile(0.75)

# Calculate IQR
IQR = Q3 - Q1

# Calculate boundaries
lower_limit = Q1 - (1.5 * IQR)
upper_limit = Q3 + (1.5 * IQR)

print("\nQ1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("\nLower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

# Identify potential outliers
df["Is_Outlier"] = (
    (df["Patient_Count"] < lower_limit) |
    (df["Patient_Count"] > upper_limit)
)

# Count outliers
outlier_count = df["Is_Outlier"].sum()

print("\nTotal Records:", len(df))
print("Potential Outliers:", outlier_count)
print("Normal Records:", len(df) - outlier_count)

# Display potential outliers
print("\nPotential Outlier Records:")

print(
    df.loc[
        df["Is_Outlier"],
        ["Date", "Day", "Hour", "Patient_Count", "Rush_Level"]
    ].head(20)
)

# Save dataset without deleting any records
output_file = project_dir / "dataset" / "outlier_checked_dataset.csv"

df.to_csv(output_file, index=False)

print("\nOutlier detection completed!")
print("Saved at:", output_file)

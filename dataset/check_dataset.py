
import csv
from collections import Counter
from pathlib import Path

# Load dataset
file_path = Path(__file__).parent / "hospital_dummy_dataset.csv"

with open(file_path, "r", newline="") as file:
    reader = csv.DictReader(file)
    data = list(reader)

print("========== DATASET INSPECTION ==========")

# Total records
print("\nTotal Records:", len(data))

# Column names
print("\nDataset Columns:")
print(reader.fieldnames)

# Display first 5 records
print("\nFirst 5 Records:")
for row in data[:5]:
    print(row)

# Check missing values
print("\nMissing Values:")
for column in reader.fieldnames:
    missing = sum(
        1 for row in data
        if not row[column] or not row[column].strip()
    )
    print(column, ":", missing)

# Check duplicate records
duplicates = len(data) - len({
    tuple(row.values()) for row in data
})

print("\nDuplicate Records:", duplicates)

# Patient count statistics
patient_column = next(
    (col for col in reader.fieldnames
     if col.lower().strip() in
     ["patient_count", "patients_count", "number_of_patients"]),
    None
)

if patient_column:
    counts = [int(row[patient_column]) for row in data]

    print("\nPatient Count Statistics:")
    print("Minimum:", min(counts))
    print("Maximum:", max(counts))
    print("Average:", round(sum(counts) / len(counts), 2))
    print("Total Patients:", sum(counts))
else:
    print("\nPatient count column not found. Check column name.")

print("\nDataset inspection completed!")

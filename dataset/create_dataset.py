
import csv
import random
from datetime import date, timedelta

random.seed(42)

hospital_name = "DHQ Hospital Attock"

# Generate 6 months (180 days) of sample data
start_date = date(2026, 1, 1)
hours = [8, 9, 10, 11, 12, 13, 14]

records = []

for day_number in range(180):
    current_date = start_date + timedelta(days=day_number)
    day_name = current_date.strftime("%A")

    is_weekend = 1 if day_name in ["Saturday", "Sunday"] else 0

    for hour in hours:

        # Expected patient count for each hour
        base_patients = {
            8: 25,
            9: 40,
            10: 45,
            11: 35,
            12: 25,
            13: 18,
            14: 12
        }

        # Generate a random patient count
        patient_count = max(
            0,
            int(random.gauss(base_patients[hour], 7))
        )

        # Generate the number of available doctors
        doctors_available = random.randint(2, 5)

        # Determine rush level
        if patient_count < 20:
            rush_level = "Low"
        elif patient_count < 35:
            rush_level = "Moderate"
        else:
            rush_level = "High"

        records.append([
            hospital_name,
            current_date,
            day_name,
            hour,
            patient_count,
            doctors_available,
            is_weekend,
            rush_level
        ])

# Save the dataset as a CSV file
file_path = "dataset/hospital_dummy_dataset.csv"

columns = [
    "Hospital",
    "Date",
    "Day",
    "Hour",
    "Patient_Count",
    "Doctors_Available",
    "Is_Weekend",
    "Rush_Level"
]

with open(file_path, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(records)

print("Dataset created successfully!")
print("Hospital:", hospital_name)
print("Total records:", len(records))
print("Saved at:", file_path)

print("\nFirst five records:")
for record in records[:5]:
    print(record)

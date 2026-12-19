
import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

# Project directory
project_dir = Path(__file__).resolve().parent.parent

# Load prepared features and target
X = pd.read_csv(project_dir / "machine_learning" / "X_features.csv")
y = pd.read_csv(project_dir / "machine_learning" / "y_target.csv").squeeze()

print("========== TRAIN TEST SPLIT ==========")

# Split dataset into 80% training and 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Display dataset sizes
print("\nOriginal Dataset:", len(X))
print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

print("\nTraining Features Shape:", X_train.shape)
print("Testing Features Shape:", X_test.shape)

print("\nTraining Target Shape:", y_train.shape)
print("Testing Target Shape:", y_test.shape)

# Save training and testing data
output_dir = project_dir / "machine_learning"

X_train.to_csv(output_dir / "X_train.csv", index=False)
X_test.to_csv(output_dir / "X_test.csv", index=False)

y_train.to_csv(output_dir / "y_train.csv", index=False)
y_test.to_csv(output_dir / "y_test.csv", index=False)

print("\nTrain-Test Split completed successfully!")
print("Training and testing files saved.")

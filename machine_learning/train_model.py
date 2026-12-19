
import pandas as pd
import joblib
from pathlib import Path
from sklearn.linear_model import LinearRegression

# Project directory
project_dir = Path(__file__).resolve().parent.parent
ml_dir = project_dir / "machine_learning"

# Load training data
X_train = pd.read_csv(ml_dir / "X_train.csv")
y_train = pd.read_csv(ml_dir / "y_train.csv").squeeze()

print("========== LINEAR REGRESSION MODEL TRAINING ==========")

# Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# Display model information
print("\nModel trained successfully!")
print("Algorithm: Linear Regression")
print("Training Records:", len(X_train))
print("Number of Features:", X_train.shape[1])

# Save trained model
model_path = ml_dir / "patient_prediction_model.pkl"
joblib.dump(model, model_path)

print("\nModel saved successfully!")
print("Saved at:", model_path)

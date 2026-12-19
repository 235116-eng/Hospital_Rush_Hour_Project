
import pandas as pd
import joblib
from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

# Project directory
project_dir = Path(__file__).resolve().parent.parent
ml_dir = project_dir / "machine_learning"

# Load testing data
X_test = pd.read_csv(ml_dir / "X_test.csv")
y_test = pd.read_csv(ml_dir / "y_test.csv").squeeze()

# Load trained model
model = joblib.load(ml_dir / "patient_prediction_model.pkl")

print("========== MODEL EVALUATION ==========")

# Make predictions
y_pred = model.predict(X_test)

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

# Display results
print("\nMean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))
print("R2 Score:", round(r2, 4))

# Compare actual and predicted values
comparison = pd.DataFrame({
    "Actual_Patients": y_test,
    "Predicted_Patients": y_pred.round(2)
})

print("\nFirst 10 Actual vs Predicted Values:")
print(comparison.head(10))

# Save predictions
comparison.to_csv(
    ml_dir / "prediction_results.csv",
    index=False
)

print("\nEvaluation completed successfully!")
print("Prediction results saved.")

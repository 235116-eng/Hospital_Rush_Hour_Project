
import pandas as pd
import joblib
import numpy as np
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project directory
project_dir = Path(__file__).resolve().parent.parent
ml_dir = project_dir / "machine_learning"

# Load training and testing data
X_train = pd.read_csv(ml_dir / "X_train.csv")
X_test = pd.read_csv(ml_dir / "X_test.csv")

y_train = pd.read_csv(ml_dir / "y_train.csv").squeeze()
y_test = pd.read_csv(ml_dir / "y_test.csv").squeeze()

# Load Linear Regression model
linear_model = joblib.load(
    ml_dir / "patient_prediction_model.pkl"
)

# Train Random Forest model
print("========== RANDOM FOREST TRAINING ==========")

rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

print("Random Forest trained successfully!")

# Make predictions
linear_predictions = linear_model.predict(X_test)
rf_predictions = rf_model.predict(X_test)

# Calculate evaluation metrics
def evaluate_model(name, actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    mse = mean_squared_error(actual, predicted)
    rmse = np.sqrt(mse)
    r2 = r2_score(actual, predicted)

    print(f"\n{name}")
    print("MAE:", round(mae, 2))
    print("MSE:", round(mse, 2))
    print("RMSE:", round(rmse, 2))
    print("R2 Score:", round(r2, 4))

    return [mae, mse, rmse, r2]

print("\n========== MODEL COMPARISON ==========")

linear_results = evaluate_model(
    "Linear Regression", y_test, linear_predictions
)

rf_results = evaluate_model(
    "Random Forest", y_test, rf_predictions
)

# Save comparison results
comparison = pd.DataFrame({
    "Metric": ["MAE", "MSE", "RMSE", "R2 Score"],
    "Linear Regression": linear_results,
    "Random Forest": rf_results
})

comparison.to_csv(
    ml_dir / "model_comparison.csv",
    index=False
)

# Save Random Forest model
joblib.dump(
    rf_model,
    ml_dir / "random_forest_model.pkl"
)

print("\nComparison saved successfully!")
print("Random Forest model saved successfully!")

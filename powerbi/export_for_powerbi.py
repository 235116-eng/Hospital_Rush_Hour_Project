import numpy as np
import pandas as pd
import joblib

df = pd.read_csv("dataset/final_hospital_dataset.csv")
model = joblib.load("machine_learning/random_forest_model.pkl")
features = pd.read_csv("machine_learning/X_features.csv")

X = (
    pd.get_dummies(df, columns=["Day"])
    .reindex(columns=features.columns, fill_value=0)
    .astype(int)
)

df["Predicted"] = np.maximum(0, np.round(model.predict(X)))
df["Error"] = df["Predicted"] - df["Patient_Count"]
df["Abs_Error"] = df["Error"].abs()

df.to_csv("dataset/powerbi_predictions.csv", index=False)
print("Saved", len(df), "rows")
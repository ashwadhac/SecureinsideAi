print("Program Started")
import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Load dataset
data = pd.read_csv("dataset/employee_logs.csv")

# Remove target column
X = data.drop("risk", axis=1)

# Train model
model = IsolationForest(
    contamination=0.3,
    random_state=42
)

model.fit(X)

# Save model
joblib.dump(model, "model/anomaly_model.pkl")

print("Model Saved Successfully!")
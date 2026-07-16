import joblib
import numpy as np

# Load trained model
model = joblib.load("model/anomaly_model.pkl")

# Sample employee data
sample = np.array([[2, 250, 5, 1, 1]])

prediction = model.predict(sample)

if prediction[0] == -1:
    print("⚠ Suspicious User")
else:
    print("✅ Normal User")
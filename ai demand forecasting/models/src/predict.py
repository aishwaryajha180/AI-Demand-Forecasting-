import joblib
import pandas as pd
from pathlib import Path


# Find the project folder
project_folder = Path(__file__).resolve().parents[2]

# Find the trained model
model_file = project_folder / "demand_model.pkl"

# Load the trained model
model = joblib.load(model_file)


# New data for prediction
new_data = pd.DataFrame({
    "Day": [11],
    "Month": [1],
    "Year": [2026],
    "Price": [47000],
    "Promotion": [1]
})


# Predict demand
prediction = model.predict(new_data)


# Display result
print("Predicted Demand:", round(prediction[0], 2), "units")
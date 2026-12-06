import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
from pathlib import Path

# Find the main project folder
project_folder = Path(__file__).resolve().parents[2]

# Find the CSV file
csv_file = project_folder / "data" / "sales_data.csv"

# Find where to save the trained model
model_file = project_folder / "demand_model.pkl"

# Load dataset
data = pd.read_csv(csv_file)

# Convert date
data["Date"] = pd.to_datetime(data["Date"])

# Create date features
data["Day"] = data["Date"].dt.day
data["Month"] = data["Date"].dt.month
data["Year"] = data["Date"].dt.year

# Input features
X = data[["Day", "Month", "Year", "Price", "Promotion"]]

# Target
y = data["Sales"]

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Save model
joblib.dump(model, model_file)

print("Model trained successfully!")
print("Dataset:", csv_file)
print("Model saved:", model_file)

# 🤖 AI Demand Forecasting System

## 📌 Project Overview

AI Demand Forecasting System is a Machine Learning project that predicts future product demand using historical sales data.

The system takes historical information such as:

- Date
- Product
- Previous Sales
- Product Price
- Promotion

The Machine Learning model learns patterns from the historical data and predicts the expected demand for a future date.

---

# 🎯 Objective

The main objective of this project is to help businesses estimate future product demand.

Demand forecasting can help businesses:

- Plan inventory
- Avoid stock shortages
- Reduce overstocking
- Understand sales patterns
- Improve business planning

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Linear Regression
- Joblib
- Streamlit
- CSV

---

# 📂 Project Structure

```text
AI-Demand-Forecasting/
│
├── data/
│   └── sales_data.csv
│
├── models/
│   └── src/
│       ├── appp.py
│       ├── predict.py
│       ├── train_model .py
│       └── utils.py
│
├── demand_model.pkl
│
└── README.md
sales_data.csv

The dataset contains:

Column	Description
Date	Date of the sale
Product	Product name
Sales	Number of units sold
Price	Product price
Promotion	Whether promotion was active

Example:

Date,Product,Sales,Price,Promotion
2026-01-01,Laptop,5,50000,0
2026-01-02,Laptop,7,50000,1
2026-01-03,Laptop,6,50000,0
2026-01-04,Laptop,8,48000,1
2026-01-05,Laptop,9,48000,1
🔄 Project Workflow
Historical Sales Data
        ↓
Data Preprocessing
        ↓
Feature Extraction
        ↓
Machine Learning Model
        ↓
Model Training
        ↓
Trained Model (.pkl)
        ↓
New Input Data
        ↓
Demand Prediction
        ↓
Streamlit Dashboard
🧠 Machine Learning Algorithm

This project uses:

Linear Regression

Linear Regression learns the relationship between the input features and the sales value.

Input Features

The model uses:

Day
Month
Year
Price
Promotion
Target
Sales

The model learns from historical sales data and predicts the expected number of units.

📦 Installation
Step 1: Install Python

Install Python 3.x on your computer.

Check whether Python is installed:

python --version

Example output:

Python 3.10.x
Step 2: Open the Project

Open the project folder in VS Code.

Project folder:

AI-Demand-Forecasting

Open the VS Code Terminal.

The terminal should be inside the project folder.

Example:

C:\Users\YourName\Desktop\ai demand forecasting>
Step 3: Install Required Libraries

Run:

pip install pandas numpy scikit-learn joblib streamlit

If pip does not work, use:

python -m pip install pandas numpy scikit-learn joblib streamlit
🚀 How to Run the Project

Follow these steps in order.

Step 1: Train the Machine Learning Model

Run:

python "models\src\train_model .py"

Expected output:

Model trained successfully!
Dataset: ...\data\sales_data.csv
Model saved: ...\demand_model.pkl

This step:

Loads the historical sales data.
Converts the date.
Creates Day, Month and Year features.
Selects the input features.
Trains the Linear Regression model.
Saves the trained model as demand_model.pkl.
Step 2: Test Demand Prediction

Run:

python "models\src\predict.py"

Expected output:

Predicted Demand: 10.9 units

The exact prediction may change if the dataset or input values are changed.

This file loads the trained model and gives it new input values.

Example input:

Day = 11
Month = 1
Year = 2026
Price = 47000
Promotion = 1

The model then predicts the expected demand.

Step 3: Start the Streamlit Dashboard

Run:

python -m streamlit run "models\src\appp.py"

Streamlit will start a local web application.

The browser should open automatically.

If it does not open automatically, copy the local URL shown in the Terminal and open it in a browser.

🌐 Streamlit Dashboard

The dashboard provides:

📦 Total Sales

Shows the total number of units sold in the historical dataset.

📊 Average Sales

Shows the average number of units sold.

💰 Average Price

Shows the average product price.

📈 Historical Sales Trend

Displays a graph showing sales over time.

🔮 Future Demand Prediction

The user can enter:

Day
Month
Year
Product Price
Promotion

Then click:

🔮 Predict Demand

The system displays:

Predicted Demand: XX.XX units
📁 File Explanation
sales_data.csv

Stores the historical sales data.

train_model .py

This file trains the Machine Learning model.

It:

Load Data
    ↓
Preprocess Data
    ↓
Create Features
    ↓
Train Linear Regression
    ↓
Save Model
demand_model.pkl

This file stores the trained Machine Learning model.

It allows the application to load the already-trained model instead of training it every time.

predict.py

This file loads the trained model and predicts demand using new input data.

appp.py

This is the Streamlit application.

It creates the web dashboard and allows users to enter values and receive demand predictions.

utils.py

This file is reserved for reusable helper functions that can be added as the project grows.

🧪 Example Prediction

Suppose the user enters:

Day: 11
Month: 1
Year: 2026
Price: ₹47,000
Promotion: Yes

The model may produce:

Predicted Demand: 10.90 units

The exact result depends on the trained dataset and model.

💡 Real-World Use

A real company could connect this system to its sales database.

Instead of:

CSV File

the system could receive:

Company Database
       ↓
Sales Data
       ↓
Machine Learning Model
       ↓
Demand Forecast
       ↓
Business Decision

For example, a company could use the forecast to estimate how many products may be needed in the coming days.

⚠️ Prototype Limitation

This project uses a small sample dataset for demonstration.

Because the dataset is small, the prediction should be considered a demonstration of the Machine Learning approach rather than a production-quality business forecast.

In a real-world system, the model should be trained using a much larger historical dataset containing:

More products
More dates
More sales records
Seasonal patterns
Customer demand
Holidays
Discounts
Promotions
Competitor information
Other relevant business factors
🔮 Future Improvements

Possible improvements include:

1. Larger Dataset

Use thousands or millions of real sales records.

2. Multiple Products

Allow the system to forecast demand for different products.

3. Better Machine Learning Models

Experiment with models such as:

Random Forest
Gradient Boosting
XGBoost
Time-Series Models
4. Database Integration

Connect the system to:

MySQL
PostgreSQL

instead of only using CSV files.

5. Advanced Dashboard

Add:

Product filters
Date filters
Sales charts
Forecast charts
Downloadable reports
6. Automated Forecasting

Automatically generate forecasts for future dates.

🎤 Interview Explanation
30-Second Explanation

"My project is an AI-based Demand Forecasting System. It uses historical sales data containing factors such as sales, price, promotion and date. I preprocess the data, extract useful date features, and train a Linear Regression model using Scikit-learn. The trained model is saved using Joblib and then used to predict future demand. I also developed a Streamlit dashboard where users can view sales trends and enter future conditions to get a demand prediction."

🎤 If the Interviewer Asks: Why Did You Build This?

Answer:

"I built this project to understand how Machine Learning can be applied to a real-world business problem. Demand forecasting can help businesses plan inventory and make better decisions based on expected future demand."

🎤 If Asked: What Is Your Input?

Answer:

"The main input features are Day, Month, Year, Price and Promotion."

🎤 If Asked: What Is Your Output?

Answer:

"The output is the predicted product demand in units."

🎤 If Asked: Which Algorithm Did You Use?

Answer:

"I used Linear Regression because it is simple, interpretable and suitable for demonstrating the relationship between the selected input features and sales."

🎤 If Asked: Where Is AI Used?

Answer:

"AI or Machine Learning is used during model training. The model learns patterns from historical sales data and uses those learned relationships to predict future demand."

🎤 If Asked: What Is the Role of the PKL File?

Answer:

"The PKL file stores the trained Machine Learning model. This allows the application to load the trained model and make predictions without retraining it every time."

🎤 If Asked: Is This a Real Company Dataset?

Answer:

"For this prototype, I used a sample historical sales dataset to demonstrate the demand forecasting approach. In a real business application, the CSV could be replaced with actual sales records from a company database."

🎤 Project Flow in One Line
Data → Preprocess → Train → Save Model → Predict → Display
▶️ Quick Run Commands

If the project is already installed, use these three commands:

1. Train Model
python "models\src\train_model .py"
2. Test Prediction
python "models\src\predict.py"
3. Open Dashboard
python -m streamlit run "models\src\appp.py"
✅ Project Status
✅ Dataset Created
✅ Data Preprocessing
✅ Machine Learning Model
✅ Model Training
✅ Model Saved
✅ Demand Prediction
✅ Streamlit Dashboard
✅ Sales Visualization
✅ Future Demand Input
✅ README Documentation
👩‍💻 Author

BTech AI/ML Student


### One important thing ⚠️

Your current project has a filename:

```text
train_model .py

with a space before .py.

That's why your command must currently be:

python "models\src\train_model .py"

If you later rename it properly to:

train_model.py

then the command becomes:

python "models\src\train_model.py"

For now, don't rename it, because your project is already working. ✅

This project uses past sales data to learn demand patterns and predict future product demand. If we change the input values, the system can give a new prediction.”

########RUN DEP#############
1  Train the model
python "models\src\train_model .py"
2 IS TEST  PREDICTION 
python "models\src\predict.py"
3 Open the dashboard
python -m streamlit run "models\src\appp.py" 
@@@@@@@@@@@@@@@@ VIVA@@@@@@@@@@@@@@@@@@@@
1. What problem does your project solve?

"It helps estimate future product demand from historical sales data, which can support inventory and business planning."

Q2. Where is Machine Learning used?

"Machine Learning is used during model training. The model learns patterns from historical sales data and uses them to predict demand."

Q3. Which algorithm did you use?

"I used Linear Regression from Scikit-learn."

Q4. Why Linear Regression?

"I selected it because it is simple, interpretable and suitable for demonstrating the relationship between the selected input features and sales."

Q5. What are your input features?

"Day, Month, Year, Price and Promotion."

Q6. What is your output?

"Predicted product demand in units."

Q7. What is the .pkl file?

"It contains the trained Machine Learning model so that I can load it later for prediction."

Q8. Why did you use Streamlit?

"Streamlit makes it easy to convert my Python Machine Learning project into an interactive web dashboard."

Q9. What is Pandas used for?

"Pandas is used to load, process and manipulate the CSV data."

Q10. What is Joblib used for?

"Joblib is used to save and load the trained Machine Learning model."
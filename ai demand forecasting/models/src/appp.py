import streamlit as st
import joblib
import pandas as pd
from pathlib import Path


# ==============================
# FIND PROJECT FILES
# ==============================

project_folder = Path(__file__).resolve().parents[2]

model_file = project_folder / "demand_model.pkl"
data_file = project_folder / "data" / "sales_data.csv"


# ==============================
# LOAD MODEL AND DATA
# ==============================

model = joblib.load(model_file)
data = pd.read_csv(data_file)

data["Date"] = pd.to_datetime(data["Date"])


# ==============================
# PAGE SETTINGS
# ==============================

st.set_page_config(
    page_title="AI Demand Forecasting",
    page_icon="🤖",
    layout="wide"
)


# ==============================
# TITLE
# ==============================

st.title("🤖 AI Demand Forecasting System")

st.write(
    "An AI-powered system that predicts product demand "
    "using historical sales data."
)

st.divider()


# ==============================
# DASHBOARD METRICS
# ==============================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📦 Total Sales",
        f"{data['Sales'].sum()} units"
    )

with col2:
    st.metric(
        "📊 Average Sales",
        f"{data['Sales'].mean():.2f} units"
    )

with col3:
    st.metric(
        "💰 Average Price",
        f"₹{data['Price'].mean():,.0f}"
    )


st.divider()


# ==============================
# SALES TREND
# ==============================

st.subheader("📈 Historical Sales Trend")

chart_data = data[["Date", "Sales"]].set_index("Date")

st.line_chart(chart_data)


st.divider()


# ==============================
# PREDICTION SECTION
# ==============================

st.subheader("🔮 Predict Future Demand")

col1, col2, col3 = st.columns(3)

with col1:
    day = st.number_input(
        "Day",
        min_value=1,
        max_value=31,
        value=11
    )

with col2:
    month = st.number_input(
        "Month",
        min_value=1,
        max_value=12,
        value=1
    )

with col3:
    year = st.number_input(
        "Year",
        min_value=2026,
        max_value=2035,
        value=2026
    )


col4, col5 = st.columns(2)

with col4:
    price = st.number_input(
        "Product Price (₹)",
        min_value=0.0,
        value=47000.0
    )

with col5:
    promotion = st.selectbox(
        "Promotion",
        ["No", "Yes"]
    )


# Convert promotion
promotion_value = 1 if promotion == "Yes" else 0


# ==============================
# PREDICT BUTTON
# ==============================

if st.button("🔮 Predict Demand", use_container_width=True):

    new_data = pd.DataFrame({
        "Day": [day],
        "Month": [month],
        "Year": [year],
        "Price": [price],
        "Promotion": [promotion_value]
    })

    prediction = model.predict(new_data)

    predicted_value = prediction[0]

    st.success(
        f"🎯 Predicted Demand: {predicted_value:.2f} units"
    )


st.divider()


# ==============================
# PROJECT INFORMATION
# ==============================

st.subheader("ℹ️ About the Project")

st.write(
    """
    This system uses historical sales data and Machine Learning
    to estimate future product demand.

    **Technology Used:**
    Python • Pandas • Scikit-learn • Linear Regression • Joblib • Streamlit
    """
)
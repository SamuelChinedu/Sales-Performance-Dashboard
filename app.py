import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.linear_model import LinearRegression
import numpy as np
from datetime import datetime, timedelta

# Page config
st.set_page_config(
    page_title="Sales Performance Dashboard - Update-24 Tech",
    page_icon="📊",
    layout="wide"
)

# Custom CSS for branding
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #0A2540;
        color: white;
        text-align: center;
        padding: 12px;
        font-size: 14px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("📊 Sales Performance Dashboard")
st.markdown("**Real-time insights into your sales data** — Built by Update-24 Tech Services")

# Mock data (you can replace with real CSV later)
dates = pd.date_range("2025-01-01", periods=30)
revenue = np.random.randint(1000, 5000, 30).cumsum()  # Cumulative for trend
daily_df = pd.DataFrame({"Date": dates, "Revenue": revenue})

# KPI calculations
total_revenue = daily_df["Revenue"].sum()
total_transactions = 150  # Mock
avg_daily = total_revenue / len(daily_df)
growth = ((daily_df["Revenue"].iloc[-1] - daily_df["Revenue"].iloc[0]) / daily_df["Revenue"].iloc[0]) * 100

# KPI cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"₦{total_revenue:,.0f}")
col2.metric("Total Transactions", total_transactions)
col3.metric("Avg Daily Revenue", f"₦{avg_daily:,.0f}")
col4.metric("Growth Rate", f"{growth:.1f}%")

# Revenue Trend + Forecast
st.markdown("### 📈 Revenue Trend & 7-Day Forecast")
st.line_chart(daily_df.set_index("Date"))

# Simple forecast (linear trend)
X = np.arange(len(daily_df)).reshape(-1, 1)
y = daily_df["Revenue"].values
model = LinearRegression().fit(X, y)
future = np.arange(len(daily_df), len(daily_df)+7).reshape(-1, 1)
pred = model.predict(future)
forecast_dates = pd.date_range(daily_df["Date"].iloc[-1] + timedelta(days=1), periods=7)
forecast_df = pd.DataFrame({"Date": forecast_dates, "Forecast": pred})

# Combine for chart
combined = pd.concat([
    daily_df.rename(columns={"Revenue": "Value"}),
    forecast_df.rename(columns={"Forecast": "Value"})
])
fig = px.line(combined, x="Date", y="Value", title="Historical + Forecast")
fig.add_vline(x=daily_df["Date"].iloc[-1], line_dash="dash", line_color="red", annotation_text="Forecast Start")
st.plotly_chart(fig, use_container_width=True)

# Top 5 Products (mock)
top_products = pd.DataFrame({
    "Product": ["Rice", "Beans", "Oil", "Sugar", "Soap"],
    "Revenue": [45000, 38000, 32000, 28000, 25000]
}).sort_values("Revenue", ascending=False)
st.markdown("### 🔥 Top 5 Products")
fig_bar = px.bar(top_products, x="Revenue", y="Product", orientation="h", title="Top Performers")
st.plotly_chart(fig_bar, use_container_width=True)

# Footer
st.markdown("""
    <div class="footer">
        Built by <strong>Update-24 Tech Services</strong> — Intelligent Digital Solutions
    </div>
""", unsafe_allow_html=True)
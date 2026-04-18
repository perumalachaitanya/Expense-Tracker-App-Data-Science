import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Expense Tracker", layout="wide")

# Title
st.title("💰 Expense Tracker Dashboard")

# Load data
df = pd.read_csv("data/cleaned_expenses.csv")
df['Date'] = pd.to_datetime(df['Date'])

# Sidebar filters
st.sidebar.header("🔍 Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

type_filter = st.sidebar.selectbox(
    "Transaction Type",
    options=["All", "Expense", "Income"]
)

# Apply filters
filtered_df = df[df['Category'].isin(category_filter)]

if type_filter != "All":
    filtered_df = filtered_df[filtered_df['Type'] == type_filter]

# Show data
if st.checkbox("Show Raw Data"):
    st.dataframe(filtered_df)

# -----------------------------
# Category-wise chart
# -----------------------------
st.subheader("📊 Category-wise Spending")

category_sum = filtered_df.groupby('Category')['Amount'].sum()

st.bar_chart(category_sum)

# -----------------------------
# Monthly trend
# -----------------------------
st.subheader("📈 Monthly Trend")

monthly = filtered_df.groupby(filtered_df['Date'].dt.month)['Amount'].sum()

st.line_chart(monthly)

# -----------------------------
# Pie chart
# -----------------------------
if type_filter == "Expense":
    st.subheader("🥧 Expense Distribution")

    pie_data = filtered_df.groupby('Category')['Amount'].sum()

    fig, ax = plt.subplots()
    ax.pie(pie_data, labels=pie_data.index, autopct='%1.1f%%')
    ax.axis('equal')

    st.pyplot(fig)

st.success("✅ Dashboard Loaded Successfully!")
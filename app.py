
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# FINAI Page Settings
st.set_page_config(
    page_title="FINAI - Financial Intelligence Assistant",
    page_icon="💰",
    layout="wide"
)

# Main Heading
st.title("💰 FINAI")
st.subheader("AI-Powered Accounting and Financial Analysis Assistant")

st.write(
    "Welcome to FINAI! Upload your financial data "
    "to analyze business performance."
)

# Sidebar
st.sidebar.title("FINAI Menu")
st.sidebar.info("Financial Analysis Dashboard")

# Upload File
st.header("📂 Upload Financial Data")

uploaded_file = st.file_uploader(
    "Upload your CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("File uploaded successfully!")
        st.subheader("Your Financial Data")
        st.dataframe(df)

        st.write("Total Records:", len(df))
        st.write("Total Columns:", len(df.columns))

    except Exception as e:
        st.error(f"Error reading file: {e}")

else:
    st.info("Please upload a CSV or Excel file to begin.")

st.caption("FINAI | Educational Project | NAVTTC AI for Everyone")

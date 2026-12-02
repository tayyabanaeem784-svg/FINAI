
import streamlit as st
import pandas as pd
import plotly.express as px
from google import genai

# Page Settings
st.set_page_config(
    page_title="FINAI - Financial Assistant",
    page_icon="💰",
    layout="wide"
)

# Main Heading
st.title("💰 FINAI")
st.subheader("AI-Powered Accounting and Financial Analysis Assistant")
st.write("Upload your financial data to analyze business performance.")

# Sidebar
st.sidebar.title("FINAI Menu")
st.sidebar.info("Financial Analysis Dashboard")

# File Upload
st.header("📂 Upload Financial Data")

uploaded_file = st.file_uploader(
    "Upload your CSV or Excel file",
    type=["csv", "xlsx"]
)

# Initialize financial data variables
df = None
revenue = 0
expenses = 0
cogs = 0
other_expenses = 0
gross_profit = 0
net_profit = 0
valid_data = False

if uploaded_file is not None:

    try:
        # Read File
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("File uploaded successfully!")

        st.subheader("Your Financial Data")
        st.dataframe(df, use_container_width=True)

        st.write("Total Records:", len(df))
        st.write("Total Columns:", len(df.columns))

        # Required Columns
        required = ["Type", "Category", "Amount (PKR)"]

        if all(col in df.columns for col in required):

            # Clean Data
            df["Amount (PKR)"] = pd.to_numeric(
                df["Amount (PKR)"], errors="coerce"
            ).fillna(0)

            df["Type"] = (
                df["Type"].astype(str).str.strip().str.lower()
            )

            df["Category"] = (
                df["Category"].astype(str).str.strip().str.lower()
            )

            # Financial Calculations
            revenue = df.loc[
                df["Type"] == "revenue", "Amount (PKR)"
            ].sum()

            expenses = df.loc[
                df["Type"] == "expense", "Amount (PKR)"
            ].sum()

            cogs = df.loc[
                (df["Type"] == "expense") &
                (df["Category"] == "cost of goods sold"),
                "Amount (PKR)"
            ].sum()

            other_expenses = expenses - cogs
            gross_profit = revenue - cogs
            net_profit = revenue - expenses

            valid_data = True

            # Financial Dashboard
            st.header("📊 Financial Dashboard")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Revenue", f"PKR {revenue:,.2f}")
            col2.metric("Total Expenses", f"PKR {expenses:,.2f}")
            col3.metric("Gross Profit", f"PKR {gross_profit:,.2f}")
            col4.metric("Net Profit", f"PKR {net_profit:,.2f}")

            # Expense Breakdown
            st.subheader("📈 Expense Breakdown")

            expense_data = pd.DataFrame({
                "Expense Type": [
                    "Cost of Goods Sold",
                    "Other Expenses"
                ],
                "Amount": [cogs, other_expenses]
            })

            fig = px.pie(
                expense_data,
                names="Expense Type",
                values="Amount",
                title="Expense Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

            # Revenue vs Expenses
            st.subheader("💹 Revenue vs Expenses")

            comparison = pd.DataFrame({
                "Financial Item": [
                    "Revenue",
                    "Expenses",
                    "Net Profit"
                ],
                "Amount": [
                    revenue,
                    expenses,
                    net_profit
                ]
            })

            fig2 = px.bar(
                comparison,
                x="Financial Item",
                y="Amount",
                title="Financial Performance"
            )

            st.plotly_chart(fig2, use_container_width=True)

            # Financial Summary
            st.subheader("📋 Financial Summary")

            summary = pd.DataFrame({
                "Metric": [
                    "Total Revenue",
                    "Cost of Goods Sold",
                    "Gross Profit",
                    "Other Expenses",
                    "Total Expenses",
                    "Net Profit"
                ],
                "Amount (PKR)": [
                    revenue,
                    cogs,
                    gross_profit,
                    other_expenses,
                    expenses,
                    net_profit
                ]
            })

            st.dataframe(summary, use_container_width=True)

            st.download_button(
                "Download Financial Summary",
                summary.to_csv(index=False).encode("utf-8"),
                file_name="FINAI_Financial_Summary.csv",
                mime="text/csv"
            )

            # Financial Ratios
            st.header("📊 Financial Ratios")

            if revenue > 0:

                gross_margin = (gross_profit / revenue) * 100
                net_margin = (net_profit / revenue) * 100
                expense_ratio = (expenses / revenue) * 100

                r1, r2, r3 = st.columns(3)

                r1.metric(
                    "Gross Profit Margin",
                    f"{gross_margin:.2f}%"
                )

                r2.metric(
                    "Net Profit Margin",
                    f"{net_margin:.2f}%"
                )

                r3.metric(
                    "Expense Ratio",
                    f"{expense_ratio:.2f}%"
                )

                # Business Insights
                st.header("💡 FINAI Business Insights")

                if net_profit > 0:
                    st.success(
                        f"Your business is profitable with a net profit "
                        f"of PKR {net_profit:,.2f}."
                    )

                elif net_profit < 0:
                    st.error(
                        f"Your business is making a loss of "
                        f"PKR {abs(net_profit):,.2f}."
                    )

                else:
                    st.info("Your business is at break-even.")

                if expense_ratio > 50:
                    st.warning(
                        "Expenses are more than 50% of revenue. "
                        "Review your costs."
                    )
                else:
                    st.success(
                        "Your expense ratio is within 50% of revenue."
                    )

                if net_margin >= 20:
                    st.success("Your net profit margin is strong.")

                elif net_margin > 0:
                    st.info(
                        "Your business is profitable, but profit "
                        "margin can improve."
                    )

                else:
                    st.warning(
                        "Work on improving business profitability."
                    )

            else:
                st.info(
                    "Revenue must be greater than zero to calculate "
                    "financial ratios and insights."
                )

        else:
            st.warning(
                "Your file must contain these columns: "
                "Type, Category, Amount (PKR)."
            )

    except Exception as e:
        st.error(f"Error reading file: {e}")

else:
    st.info("Please upload a CSV or Excel file to begin.")

# Footer
st.caption("FINAI | Educational Project | NAVTTC AI for Everyone")

# AI Financial Analyst
st.divider()
st.header("🤖 FINAI AI Financial Analyst")
st.write("Ask AI to analyze your business financial performance.")

if valid_data:

    user_question = st.text_area(
        "Ask a financial question",
        placeholder="Example: How can I improve my business profit?"
    )

    if st.button("Generate AI Analysis"):

        try:
            # Connect to Gemini API
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            # Prepare financial data
            financial_data = df.head(50).to_csv(index=False)

            prompt = f"""
You are FINAI, an AI Financial Analyst.

Analyze the following business financial data.

Total Revenue: PKR {revenue:,.2f}
Total Expenses: PKR {expenses:,.2f}
Cost of Goods Sold: PKR {cogs:,.2f}
Other Expenses: PKR {other_expenses:,.2f}
Gross Profit: PKR {gross_profit:,.2f}
Net Profit: PKR {net_profit:,.2f}

Financial Data:
{financial_data}

User Question:
{user_question if user_question else "Give a complete financial analysis and recommendations."}

Please provide:

1. Financial performance analysis.
2. Important observations.
3. Business improvement recommendations.
4. Potential financial risks.

Use simple English.
Base your analysis on the supplied data.
Do not invent missing financial facts.
Mention when information is insufficient.
"""

            with st.spinner("AI is analyzing your financial data..."):

                response = client.interactions.create(
                    model="gemini-3.5-flash-lite",
                    input=prompt
                )

            st.subheader("📊 AI Financial Analysis")

            if response.output_text:
                st.markdown(response.output_text)
            else:
                st.warning("AI returned an empty response. Please try again.")

        except Exception as e:
            st.error(f"AI Analysis Error: {e}")

else:
    st.info(
        "Please upload a valid financial file with the required "
        "columns to use AI Financial Analysis."
    )

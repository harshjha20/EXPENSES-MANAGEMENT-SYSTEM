import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import altair as alt  # Altair charting library for better control

API_URL = "http://127.0.0.1:8000"

def analytics_tab():
    st.title("Expense Analytics")

    # Date input columns
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1), key="start_date")
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5), key="end_date")

    # Button to fetch analytics
    if st.button("Get Analytics", key="analytics_button"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        try:
            response = requests.post(f"{API_URL}/analytics/", json=payload)

            if response.status_code == 200:
                response_data = response.json()
                st.write("📊 Raw Analytics Data:", response_data)

                # Build DataFrame
                data = {
                    "Category": list(response_data.keys()),
                    "Total": [response_data[cat]["total"] for cat in response_data],
                    "Percentage": [response_data[cat]["percentage"] for cat in response_data]
                }

                df = pd.DataFrame(data)
                df_sorted = df.sort_values(by="Percentage", ascending=False)

                # Show table
                st.subheader("Sorted Expense Table")
                st.table(df_sorted)

                # Bar chart for Percentage
                st.subheader("Expense Breakdown by Percentage")
                st.bar_chart(
                    data=df_sorted.set_index("Category")["Percentage"],
                    use_container_width=True
                )

                # Stacked chart: Total and Percentage together
                st.subheader("Expense Breakdown: Total vs Percentage")
                df_melted = df_sorted.melt(
                    id_vars=["Category"],
                    value_vars=["Total", "Percentage"],
                    var_name="Metric",
                    value_name="Value"
                )

                stacked_chart = alt.Chart(df_melted).mark_bar().encode(
                    x=alt.X("Category:N", sort=None),
                    y="Value:Q",
                    color="Metric:N",
                    tooltip=["Category", "Metric", "Value"]
                ).properties(width=700, height=400)

                st.altair_chart(stacked_chart, use_container_width=True)

            else:
                st.error(f"Backend error: {response.status_code}")

        except requests.exceptions.RequestException as e:
            st.error(f"Error connecting to backend: {e}")

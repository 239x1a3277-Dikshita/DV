import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Student Dashboard", layout="wide")

# Load dataset
data = pd.read_csv("student_data.csv")

st.title("Student Academic Performance Dashboard")

# Sidebar filters
dept = st.sidebar.multiselect("Select Department", data["Department"].unique())
year = st.sidebar.multiselect("Select Year", data["Year"].unique())

filtered_data = data[
    (data["Department"].isin(dept)) &
    (data["Year"].isin(year))
]

# KPI Section
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(filtered_data))
col2.metric("Average Marks", round(filtered_data["Marks"].mean(), 2))
col3.metric("Average Attendance", round(filtered_data["Attendance"].mean(), 2))
col4.metric(
    "Placement %",
    round((filtered_data["Placement Status"] == "Placed").mean() * 100, 2)
)

# Charts
col5, col6 = st.columns(2)

fig1 = px.bar(
    filtered_data.groupby("Department")["Marks"].mean().reset_index(),
    x="Department",
    y="Marks",
    title="Average Marks by Department"
)

fig2 = px.pie(
    filtered_data,
    names="Placement Status",
    title="Placement Distribution"
)

col5.plotly_chart(fig1, use_container_width=True)
col6.plotly_chart(fig2, use_container_width=True)

fig3 = px.histogram(
    filtered_data,
    x="Marks",
    title="Marks Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

st.subheader("Detailed Data")
st.dataframe(filtered_data)

# Insight Section
st.subheader("Insights")

if filtered_data["Marks"].mean() > 75:
    st.success("Overall Academic Performance is Good.")
else:
    st.warning("Academic Performance Needs Improvement.")

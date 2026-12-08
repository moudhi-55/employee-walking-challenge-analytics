import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Walking Challenge Dashboard",
    page_icon="🚶",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("employee_walking_data.csv")

df = load_data()
df = df.rename(columns={
    "date": "Date",
    "daily_steps": "Steps",
    "department": "Department",
    "employee_id": "Employee_ID"
})

df["Date"] = pd.to_datetime(df["Date"])
st.title("🚶 Employee Walking Challenge")
st.subheader("November 2026 | Interactive Dashboard")

departments = ["All"] + sorted(df["Department"].dropna().unique().tolist())
selected_department = st.selectbox("Select Department", departments)

if selected_department != "All":
    data = df[df["Department"] == selected_department]
else:
    data = df.copy()

total_steps = data["Steps"].sum()
avg_steps = data["Steps"].mean()
goal_rate = (data["Steps"].ge(7000).mean()) * 100
employees = data["Employee_ID"].nunique()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Steps", f"{total_steps:,.0f}")
c2.metric("Average Daily Steps", f"{avg_steps:,.0f}")
c3.metric("Goal Achievement", f"{goal_rate:.1f}%")
c4.metric("Employees", employees)

st.divider()

daily = data.groupby("Date", as_index=False)["Steps"].mean()
fig1 = px.line(
    daily, x="Date", y="Steps",
    title="Daily Average Steps",
    markers=True
)
fig1.add_hline(y=7000, line_dash="dash", annotation_text="7,000 Goal")
st.plotly_chart(fig1, use_container_width=True)

department = data.groupby("Department", as_index=False)["Steps"].mean()
fig2 = px.bar(
    department, x="Department", y="Steps",
    title="Average Steps by Department",
    color="Department"
)
st.plotly_chart(fig2, use_container_width=True)

top_employees = (
    data.groupby("Employee_ID", as_index=False)["Steps"]
    .sum()
    .sort_values("Steps", ascending=False)
    .head(10)
)

st.subheader("Top 10 Employees")
st.dataframe(top_employees)

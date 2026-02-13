import streamlit as st
import pandas as pd

# =====================
# PAGE CONFIG
# =====================
st.set_page_config(
    page_title="Job Market Dashboard",
    page_icon="📊",
    layout="wide"
)

# =====================
# TITLE
# =====================
st.title("📊 Job Market Analytics Dashboard")
st.markdown("Analyze job roles, salaries, and job types interactively.")

# =====================
# LOAD DATA
# =====================
df = pd.read_csv("job.csv")

# =====================
# SIDEBAR FILTERS
# =====================
st.sidebar.header("🔍 Filters")

location = st.sidebar.selectbox(
    "Select Location",
    ["All"] + sorted(df["Location"].unique())
)

role = st.sidebar.selectbox(
    "Select Role",
    ["All"] + sorted(df["Role"].unique())
)

filtered_df = df.copy()

if location != "All":
    filtered_df = filtered_df[filtered_df["Location"] == location]

if role != "All":
    filtered_df = filtered_df[filtered_df["Role"] == role]

# =====================
# KPI METRICS
# =====================
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric(
    label="Total Jobs",
    value=len(filtered_df)
)

col2.metric(
    label="Average Salary",
    value=f"₹ {int(filtered_df['Salary'].mean())}"
)

col3.metric(
    label="Top Role",
    value=filtered_df["Role"].mode()[0]
)

# =====================
# DATA TABLE
# =====================
st.subheader("📋 Job Data")
st.dataframe(filtered_df, use_container_width=True)

# =====================
# CHARTS
# =====================
st.subheader("📈 Visual Insights")

chart_col1, chart_col2 = st.columns(2)

# Bar Chart
with chart_col1:
    st.markdown("### Average Salary by Role")
    salary_by_role = filtered_df.groupby("Role")["Salary"].mean()
    st.bar_chart(salary_by_role)

# Job Type Distribution
with chart_col2:
    st.markdown("### Job Type Distribution")
    job_type_count = filtered_df["Job_Type"].value_counts()
    st.write(job_type_count)

# =====================
# FOOTER
# =====================
st.markdown("---")
st.markdown(
    "📌 Built using Python, Pandas, and Streamlit",
    unsafe_allow_html=True
)
import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(layout="wide")
st.markdown("""
<style>

[data-testid="metric-container"] {
    background-color: #FFFFFF;
    border: 1px solid #E6E6E6;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

st.title("📈 Behavioral Insights")
st.markdown("""
### Learner Engagement & Behavioral Analytics
""")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------


users = pd.read_csv("Data/users.csv")
courses = pd.read_csv("Data/courses.csv")
transactions = pd.read_csv("Data/transactions.csv")

# ---------------------------------------------------
# MERGE DATA
# ---------------------------------------------------

merged = transactions.merge(users, on='UserID')
merged = merged.merge(courses, on='CourseID')
st.sidebar.header("Filters")

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=merged['Gender'].unique(),
    default=merged['Gender'].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Course Category",
    options=merged['CourseCategory'].unique(),
    default=merged['CourseCategory'].unique()
)

merged = merged[
    (merged['Gender'].isin(gender_filter)) &
    (merged['CourseCategory'].isin(category_filter))
]
# ---------------------------------------------------
# AGE GROUPS
# ---------------------------------------------------

bins = [0, 18, 25, 35, 45, 100]
labels = ['Under 18', '18-25', '26-35', '36-45', '45+']

merged['AgeGroup'] = pd.cut(
    merged['Age'],
    bins=bins,
    labels=labels,
    right=False
)

# ---------------------------------------------------
# KPI SECTION
# ---------------------------------------------------

avg_courses = round(
    merged.groupby('UserID').size().mean(),
    2
)

active_users = merged['UserID'].nunique()

top_user = (
    merged.groupby('UserName')
    .size()
    .sort_values(ascending=False)
    .index[0]
)

col1, col2, col3 = st.columns(3)

col1.metric("Avg Courses per User", avg_courses)
col2.metric("Active Users", active_users)
col3.metric("Top Active Learner", top_user)

# ---------------------------------------------------
# TOP ACTIVE LEARNERS
# ---------------------------------------------------

st.subheader("📌 Top Active Learners")

top_users = (
    merged.groupby('UserName')
    .size()
    .reset_index(name='Enrollments')
    .sort_values(by='Enrollments', ascending=False)
    .head(10)
)

fig1 = px.bar(
    top_users,
    x='UserName',
    y='Enrollments',
    color='Enrollments'
)

st.plotly_chart(fig1, use_container_width=True)

st.info("""
Insight:
Highly active learners indicate strong platform engagement
and can help identify loyal learner segments.
""")

# ---------------------------------------------------
# AGE GROUP vs CATEGORY HEATMAP
# ---------------------------------------------------

st.subheader("📌 Age Group vs Course Category")

heatmap_data = pd.pivot_table(
    merged,
    index='AgeGroup',
    columns='CourseCategory',
    values='TransactionID',
    aggfunc='count',
    fill_value=0
)

fig, ax = plt.subplots(figsize=(12, 5))

sns.heatmap(
    heatmap_data,
    annot=True,
    cmap='Blues',
    ax=ax
)

st.pyplot(fig)

st.info("""
Insight:
The heatmap highlights which learner age groups
prefer specific course categories.
""")

# ---------------------------------------------------
# ENROLLMENT TREND
# ---------------------------------------------------

st.subheader("📌 Enrollment Trend Over Time")

merged['TransactionDate'] = pd.to_datetime(
    merged['TransactionDate']
)

trend_data = (
    merged.groupby(
        merged['TransactionDate'].dt.date
    )
    .size()
    .reset_index(name='Enrollments')
)

fig2 = px.line(
    trend_data,
    x='TransactionDate',
    y='Enrollments'
)

st.plotly_chart(fig2, use_container_width=True)

st.info("""
Insight:
Enrollment trend analysis helps track
platform growth and learner activity over time.
""")
# ---------------------------------------------------
# DATASET PREVIEW
# ---------------------------------------------------
st.markdown("---")
# ---------------------------------------------------
# USER SEGMENTATION
# ---------------------------------------------------

st.subheader("📌 Learner Segmentation")

user_activity = (
    merged.groupby('UserName')
    .size()
    .reset_index(name='Enrollments')
)

user_activity['Segment'] = user_activity['Enrollments'].apply(
    lambda x: 'Highly Active' if x >= 5 else 'Moderately Active'
)

segment_chart = user_activity['Segment'].value_counts().reset_index()
segment_chart.columns = ['Segment', 'Users']

fig3 = px.pie(
    segment_chart,
    names='Segment',
    values='Users',
    hole=0.4
)

st.plotly_chart(fig3, use_container_width=True)

st.markdown("""
<center>
Built with ❤️ using Streamlit | EduPro Analytics Project
</center>
""", unsafe_allow_html=True)
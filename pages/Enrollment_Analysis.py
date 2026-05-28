import streamlit as st
import pandas as pd
import plotly.express as px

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

st.title("📚 Course Enrollment Analysis")
st.markdown("""
### Enrollment Patterns & Course Popularity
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

# ---------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------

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

level_filter = st.sidebar.multiselect(
    "Select Course Level",
    options=merged['CourseLevel'].unique(),
    default=merged['CourseLevel'].unique()
)

# ---------------------------------------------------
# APPLY FILTERS
# ---------------------------------------------------

merged = merged[
    (merged['Gender'].isin(gender_filter)) &
    (merged['CourseCategory'].isin(category_filter)) &
    (merged['CourseLevel'].isin(level_filter))
]

# ---------------------------------------------------
# KPIs
# ---------------------------------------------------

total_enrollments = merged.shape[0]
top_category = merged['CourseCategory'].mode()[0]
top_level = merged['CourseLevel'].mode()[0]
top_type = merged['CourseType'].mode()[0]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Enrollments", total_enrollments)
col2.metric("Top Category", top_category)
col3.metric("Top Level", top_level)
col4.metric("Top Type", top_type)

# ---------------------------------------------------
# CATEGORY POPULARITY
# ---------------------------------------------------

st.subheader("📌 Course Category Popularity")

category_chart = merged['CourseCategory'].value_counts().reset_index()
category_chart.columns = ['Category', 'Enrollments']

fig1 = px.bar(
    category_chart,
    x='Category',
    y='Enrollments',
    color='Category'
)

st.plotly_chart(fig1, use_container_width=True)

st.info("""
Insight:
Highly enrolled categories indicate strong learner demand
and help EduPro prioritize future course development.
""")

# ---------------------------------------------------
# COURSE LEVEL DISTRIBUTION
# ---------------------------------------------------

st.subheader("📌 Course Level Distribution")

level_chart = merged['CourseLevel'].value_counts().reset_index()
level_chart.columns = ['Level', 'Count']

fig2 = px.bar(
    level_chart,
    x='Level',
    y='Count',
    color='Level'
)

st.plotly_chart(fig2, use_container_width=True)

st.info("""
Insight:
Course level analysis helps identify whether learners
prefer beginner, intermediate, or advanced learning paths.
""")

# ---------------------------------------------------
# COURSE TYPE ANALYSIS
# ---------------------------------------------------

st.subheader("📌 Free vs Paid Courses")

type_chart = merged['CourseType'].value_counts().reset_index()
type_chart.columns = ['Type', 'Count']

fig3 = px.pie(
    type_chart,
    names='Type',
    values='Count'
)

st.plotly_chart(fig3, use_container_width=True)

st.info("""
Insight:
Free vs paid course analysis helps understand
learner willingness to invest in education.
""")
# ---------------------------------------------------
# DATASET PREVIEW
# ---------------------------------------------------
# ---------------------------------------------------
# DOWNLOAD BUTTON
# ---------------------------------------------------

csv = merged.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name='edupro_filtered_data.csv',
    mime='text/csv'
)
with st.expander("View Dataset Preview"):
    st.dataframe(merged.head(20))
    
# ---------------------------------------------------
# TOP COURSES
# ---------------------------------------------------

st.subheader("📌 Top Enrolled Courses")

top_courses = (
    merged.groupby('CourseName')
    .size()
    .reset_index(name='Enrollments')
    .sort_values(by='Enrollments', ascending=False)
    .head(10)
)

st.dataframe(top_courses)

st.markdown("---")
# ---------------------------------------------------
# CATEGORY vs LEVEL
# ---------------------------------------------------

st.subheader("📌 Category vs Course Level")

cross_chart = (
    merged.groupby(['CourseCategory', 'CourseLevel'])
    .size()
    .reset_index(name='Enrollments')
)

fig4 = px.bar(
    cross_chart,
    x='CourseCategory',
    y='Enrollments',
    color='CourseLevel',
    barmode='group'
)

st.plotly_chart(fig4, use_container_width=True)

st.markdown("""
<center>
Built with ❤️ using Streamlit | EduPro Analytics Project
</center>
""", unsafe_allow_html=True)    
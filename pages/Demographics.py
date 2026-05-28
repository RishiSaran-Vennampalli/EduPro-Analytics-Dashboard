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

st.title("👥 Learner Demographics Analysis")
st.markdown("""
### Learner Intelligence & Demographic Insights
""")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

users = pd.read_csv("Data/users.csv")
transactions = pd.read_csv("Data/transactions.csv")
st.sidebar.header("Filters")

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=users['Gender'].unique(),
    default=users['Gender'].unique()
)

users = users[
    users['Gender'].isin(gender_filter)
]

# ---------------------------------------------------
# AGE GROUPS
# ---------------------------------------------------

bins = [0, 18, 25, 35, 45, 100]
labels = ['Under 18', '18-25', '26-35', '36-45', '45+']

users['AgeGroup'] = pd.cut(
    users['Age'],
    bins=bins,
    labels=labels,
    right=False
)

# ---------------------------------------------------
# KPIs
# ---------------------------------------------------

total_users = users['UserID'].nunique()
avg_age = round(users['Age'].mean(), 1)
male_count = users[users['Gender'] == 'Male'].shape[0]
female_count = users[users['Gender'] == 'Female'].shape[0]

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Learners", total_users)
col2.metric("Average Age", avg_age)
col3.metric("Male Learners", male_count)
col4.metric("Female Learners", female_count)

# ---------------------------------------------------
# AGE DISTRIBUTION
# ---------------------------------------------------

st.subheader("📌 Age Group Distribution")

age_chart = users['AgeGroup'].value_counts().reset_index()
age_chart.columns = ['AgeGroup', 'Count']

fig1 = px.bar(
    age_chart,
    x='AgeGroup',
    y='Count',
    color='AgeGroup'
)

st.plotly_chart(fig1, use_container_width=True)

st.info("""
Insight:
The dashboard identifies the dominant learner age groups
and helps EduPro target the most active demographic segments.
""")

# ---------------------------------------------------
# GENDER DISTRIBUTION
# ---------------------------------------------------

st.subheader("📌 Gender Distribution")

gender_chart = users['Gender'].value_counts().reset_index()
gender_chart.columns = ['Gender', 'Count']

fig2 = px.pie(
    gender_chart,
    names='Gender',
    values='Count'
)

st.plotly_chart(fig2, use_container_width=True)

st.info("""
Insight:
Gender participation analysis helps evaluate inclusivity
and diversity across the EduPro platform.
""")
# ---------------------------------------------------
# DATASET PREVIEW
# ---------------------------------------------------
st.markdown("---")

st.markdown("""
<center>
Built with ❤️ using Streamlit | EduPro Analytics Project
</center>
""", unsafe_allow_html=True)
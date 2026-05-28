import streamlit as st

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="EduPro Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)


# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #F5F7FA;
}

h1 {
    color: #1F4E79;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HOME PAGE
# ---------------------------------------------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161B22;
}

/* Metric cards */
[data-testid="metric-container"] {
    background-color: #1E2633;
    border: 1px solid #2F3B52;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.25);
}

/* Headers */
h1, h2, h3 {
    color: #4DA3FF;
}

</style>
""", unsafe_allow_html=True)
st.title("📊 EduPro Learner Analytics Dashboard")


st.markdown("""
Welcome to the EduPro Learner Intelligence Platform.

This dashboard helps analyze:
- Learner demographics
- Course enrollment behavior
- Course popularity
- Behavioral insights
- Platform engagement trends

Use the sidebar to navigate between pages.
""")

# ---------------------------------------------------
# DASHBOARD FEATURES
# ---------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.info("👥 Demographics Analysis")

with col2:
    st.success("📚 Enrollment Analysis")

with col3:
    st.warning("📈 Behavioral Insights")

# ---------------------------------------------------
# PROJECT OVERVIEW
# ---------------------------------------------------

st.subheader("🎯 Project Objectives")

st.markdown("""
This project helps EduPro understand:

- Which learner groups are most active
- Which course categories are popular
- Gender-based learning preferences
- Beginner vs advanced course demand
- Learner engagement patterns

The dashboard enables data-driven educational planning.
""")
st.markdown("---")

st.markdown("""
<center>
Built with ❤️ using Streamlit | EduPro Analytics Project
</center>
""", unsafe_allow_html=True)
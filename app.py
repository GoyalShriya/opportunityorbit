import streamlit as st

from config.settings import (
    PROJECT_NAME,
    PROJECT_DESCRIPTION,
    APP_VERSION,
)

st.set_page_config(
    page_title=PROJECT_NAME,
    page_icon="🌎",
    layout="wide",
)

st.title("🌎 OpportunityOrbit")

st.subheader("Discover opportunities. Build your pathway.")

st.write(PROJECT_DESCRIPTION)

st.divider()

st.markdown(
    """
    ### Welcome to OpportunityOrbit

    OpportunityOrbit helps students discover opportunities
    aligned with their goals, eligibility, circumstances,
    and career aspirations.

    **Our goal:** Make opportunity discovery more accessible,
    actionable, and personalized.
    """
)

st.markdown("### Platform Modules")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("#### 👤 Student Profile")
    st.write("Build a profile to personalize recommendations.")

with col2:
    st.markdown("#### 🎯 Opportunity Matches")
    st.write("Discover opportunities tailored to your profile.")

with col3:
    st.markdown("#### 📊 Institutional Insights")
    st.write("Understand opportunity access and barriers.")

st.divider()

st.caption(f"OpportunityOrbit | Version {APP_VERSION}")
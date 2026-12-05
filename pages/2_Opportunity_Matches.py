
import streamlit as st
import pandas as pd

from orbit.ingest import load_seed_opportunities, ingest_opportunities
from orbit.matching import run_opportunity_analysis


st.title("🎯 Opportunity Matches")

st.write(
    "Discover scholarships, internships, grants, and training "
    "programs matched to your goals and circumstances."
)

st.divider()

# 1. Check for an existing student profile
student = st.session_state.get("student_profile")

if not student:
    st.warning(
        "Please complete your Student Profile before viewing "
        "personalized opportunity matches."
    )
    st.page_link(
        "pages/1_Student_Profile.py",
        label="Complete Student Profile",
        icon="👤",
    )
    st.stop()


# 2. Load the built-in opportunity catalog
try:
    opportunities = load_seed_opportunities()
except Exception as error:
    st.error(f"Could not load the opportunity catalog: {error}")
    st.stop()


# 3. Allow an additional opportunity spreadsheet
st.subheader("Opportunity Catalog")

uploaded_file = st.file_uploader(
    "Upload an opportunity catalog (CSV or Excel)",
    type=["csv", "xlsx", "xls"],
    help="Your file must follow the OpportunityOrbit opportunity template.",
)

if uploaded_file is not None:
    upload_result = ingest_opportunities(uploaded_file)

    if upload_result["valid"]:
        uploaded_opportunities = upload_result["data"]

        opportunities = pd.concat(
            [opportunities, uploaded_opportunities],
            ignore_index=True,
        )

        opportunities = opportunities.drop_duplicates(
            subset=["opportunity_id"],
            keep="last",
        )

        st.success(
            f"Successfully loaded {len(uploaded_opportunities)} "
            "uploaded opportunities."
        )
    else:
        st.error("The uploaded file has validation errors.")

        for error in upload_result["errors"]:
            st.write(f"- {error}")

        st.stop()


# 4. Check whether opportunities are available
if opportunities.empty:
    st.warning(
        "Your opportunity catalog is currently empty. "
        "Upload a completed opportunity spreadsheet to generate matches."
    )
    st.info(
        "The built-in catalog will be populated with curated "
        "opportunities as part of the project."
    )
    st.stop()


# 5. Run the opportunity analysis
st.subheader("Your Personalized Recommendations")

with st.spinner("Analyzing opportunities against your profile..."):

    try:
        analysis = run_opportunity_analysis(
            student,
            opportunities,
        )

    except Exception as error:
        st.error(f"Could not complete opportunity analysis: {error}")
        st.stop()


matches = analysis["matches"]
recommendations = analysis["recommendations"]
barrier_cost = analysis["barrier_cost"]


# 6. Display summary metrics
eligible_count = (
    matches["eligibility_status"] == "Eligible"
).sum()

near_eligible_count = (
    matches["eligibility_status"] == "Near-eligible"
).sum()

not_now_count = (
    matches["eligibility_status"] == "Not now"
).sum()

col1, col2, col3 = st.columns(3)

col1.metric("Eligible", int(eligible_count))
col2.metric("Near-eligible", int(near_eligible_count))
col3.metric("Not now", int(not_now_count))


# 7. Display ranked recommendations
st.divider()

st.subheader("🏆 Ranked Opportunities")

if recommendations.empty:
    st.info(
        "No eligible or near-eligible opportunities were found. "
        "Try reviewing your profile or uploading more opportunities."
    )

else:
    for rank, (_, opportunity) in enumerate(
        recommendations.iterrows(),
        start=1,
    ):

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:
                st.markdown(
                    f"### {rank}. {opportunity.get('name', 'Unnamed Opportunity')}"
                )

                st.caption(
                    f"Provider: {opportunity.get('provider', 'Not specified')}"
                )

                st.write(
                    f"Eligibility: **{opportunity['eligibility_status']}**"
                )

            with col2:
                st.metric(
                    "Pathway Score",
                    f"{opportunity['pathway_score']:.1f}/100",
                )

            st.write(opportunity["why_this"])

            gaps = opportunity.get("gaps", [])

            if gaps:
                st.warning("Remaining requirements: " + ", ".join(gaps))
            else:
                st.success("You meet the listed eligibility requirements.")

            opportunity_url = opportunity.get("url")

            if isinstance(opportunity_url, str) and opportunity_url.startswith(
                ("https://", "http://")
            ):
                st.link_button(
                    "View Official Opportunity",
                    opportunity_url,
                )


# 8. Display Barrier Cost
st.divider()

st.subheader("💡 Opportunity Barrier Cost")

st.write(
    "See the estimated opportunity value associated with "
    "resolving your remaining barriers."
)

if barrier_cost.empty:
    st.info(
        "No single-barrier Near-eligible opportunities were identified."
    )

else:
    for _, barrier in barrier_cost.iterrows():

        st.metric(
            label=(
                f"{barrier['barrier']} — "
                f"{int(barrier['opportunity_count'])} opportunities"
            ),
            value=f"${barrier['expected_benefit_usd']:,.0f}",
        )


# 9. Display complete matching results
with st.expander("View all opportunity eligibility results"):

    display_columns = [
        column
        for column in [
            "name",
            "provider",
            "eligibility_status",
            "gaps",
        ]
        if column in matches.columns
    ]

    st.dataframe(
        matches[display_columns],
        use_container_width=True,
        hide_index=True,
    )

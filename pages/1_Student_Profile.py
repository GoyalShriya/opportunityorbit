
import streamlit as st

from orbit.survey import SURVEY_QUESTIONS, build_student_profile


st.set_page_config(
    page_title="Student Profile | OpportunityOrbit",
    page_icon="👤",
    layout="wide",
)

st.title("👤 Student Profile")

st.write(
    "Answer a few questions to discover scholarships, "
    "internships, and training opportunities that match your goals."
)

st.caption("Approximately 5 minutes | No personal identifiers collected")

st.divider()

with st.form("student_profile_form"):

    responses = {}

    for question_id, question in SURVEY_QUESTIONS.items():

        label = question["label"]
        question_type = question.get("type", "select")

        if question_type == "number":
            responses[question_id] = st.number_input(
                label,
                min_value=0.0,
                value=None,
                step=1.0,
                format="%.2f",
            )

        elif question_type == "text":
            responses[question_id] = st.text_input(label)

        else:
            options = question.get("options", [])

            selected = st.selectbox(
                label,
                ["Select an answer"] + options,
            )

            responses[question_id] = (
                None if selected == "Select an answer"
                else selected
            )

    submitted = st.form_submit_button(
        "Save My Student Profile",
        type="primary",
        use_container_width=True,
    )


if submitted:

    student_profile = build_student_profile(responses)

    st.session_state["student_profile"] = student_profile

    st.success("Your student profile has been created!")

    st.subheader("Profile Summary")

    completed_answers = sum(
    value is not None and value != ""
    for value in student_profile.values()
)

    st.metric(
        "Questions answered",
        f"{completed_answers}/{len(SURVEY_QUESTIONS)}",
    )

    with st.expander("Review your responses"):
        for question_id, value in student_profile.items():
            label = SURVEY_QUESTIONS[question_id]["label"]
            st.write(f"**{label}**")
            st.write(value if value not in (None, "") else "Not provided")

    st.info(
        "Your responses are held in your current Streamlit session. "
        "They are not submitted to a student records database."
    )

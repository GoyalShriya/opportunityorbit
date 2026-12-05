
SURVEY_QUESTIONS = {
    "education_level": {
        "label": "What is your current education level?",
        "options": [
            "High school",
            "Community college",
            "Undergraduate",
            "Graduate",
            "Other",
        ],
    },
    "gpa_band": {
        "label": "What is your current GPA?",
        "options": [
            "Below 2.0",
            "2.0–2.49",
            "2.5–2.99",
            "3.0–3.49",
            "3.5–4.0",
            "Prefer not to say",
        ],
    },
    "field": {
        "label": "What field are you interested in?",
        "options": [
            "Business",
            "Computer Science",
            "Education",
            "Engineering",
            "Healthcare",
            "Liberal Arts",
            "Trades",
            "Other",
        ],
    },
    "location": {
        "label": "Where are you located?",
        "options": [
            "Chicago",
            "Illinois (outside Chicago)",
            "Other US location",
        ],
    },
    "hours_per_week": {
        "label": "How many hours per week can you dedicate to applications or training?",
        "options": ["1–2", "3–5", "6–10", "11–15", "More than 15"],
    },
    "max_budget": {
        "label": "What is the maximum amount you can spend to participate?",
        "options": ["$0", "$1–$50", "$51–$100", "More than $100"],
    },
    "fafsa": {
        "label": "Have you completed or are you willing to complete FAFSA?",
        "options": ["Yes", "No", "Not sure"],
    },
    "recommendation": {
        "label": "Can you obtain a recommendation if required?",
        "options": ["Yes", "No", "Not sure"],
    },
    "essay_readiness": {
        "label": "Are you ready to write an application essay?",
        "options": ["Yes", "No", "Need help"],
    },
    "transcript": {
        "label": "Can you access your academic transcript?",
        "options": ["Yes", "No", "Not sure"],
    },
    "transportation": {
        "label": "Do you have reliable transportation?",
        "options": ["Yes", "No", "Sometimes"],
    },
    "caregiving": {
        "label": "Do caregiving responsibilities limit your availability?",
        "options": ["Yes", "No", "Sometimes"],
    },
    "internet": {
        "label": "Do you have reliable internet access?",
        "options": ["Yes", "No", "Sometimes"],
    },
    "device": {
        "label": "Do you have access to a computer or suitable device?",
        "options": ["Yes", "No", "Sometimes"],
    },
    "target_career": {
        "label": "What career or occupation are you interested in?",
        "options": [
            "Business and Finance",
            "Computer and Technology",
            "Education",
            "Healthcare",
            "Engineering",
            "Skilled Trades",
            "Undecided",
            "Other",
        ],
    },
    "current_hourly_wage": {
        "label": "What is your current hourly wage in USD, if applicable?",
        "type": "number",
        "required": False,
    },
    "known_opportunities": {
        "label": "Which opportunities have you already heard about or applied to?",
        "type": "text",
        "required": False,
    },
    "citizenship_filter": {
        "label": "Would you like to filter for opportunities open regardless of citizenship?",
        "options": ["Yes", "No"],
    },
}


def build_student_profile(responses):
    """
    Organize survey responses into a student profile.

    No identifying information is collected.
    """
    profile = {}

    for question_id in SURVEY_QUESTIONS:
        profile[question_id] = responses.get(question_id)

    return profile

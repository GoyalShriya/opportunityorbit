


import pandas as pd

from orbit.eligibility import evaluate_eligibility


def sample_opportunity():
    return pd.Series({
        "min_gpa": 2.5,
        "education_levels": "Undergraduate",
        "fields": "All",
        "location_requirement": "Illinois",
        "requires_fafsa": True,
        "requires_essay": True,
        "requires_transcript": False,
        "recommendations_required": 1,
    })


def sample_student():
    return {
        "education_level": "Undergraduate",
        "gpa_band": "3.0–3.49",
        "field": "Business",
        "location": "Chicago",
        "fafsa": "Yes",
        "essay_readiness": "Yes",
        "transcript": "Yes",
        "recommendation_count": 1,
    }


def test_eligible_student():
    result = evaluate_eligibility(
        sample_student(),
        sample_opportunity()
    )

    assert result["status"] == "Eligible"
    assert result["gaps"] == []


def test_near_eligible_student():
    student = sample_student()
    student["fafsa"] = "No"

    result = evaluate_eligibility(
        student,
        sample_opportunity()
    )

    assert result["status"] == "Near-eligible"
    assert "FAFSA completion required" in result["closable_gaps"]


def test_not_now_student():
    student = sample_student()
    student["education_level"] = "High school"

    result = evaluate_eligibility(
        student,
        sample_opportunity()
    )

    assert result["status"] == "Not now"
    assert len(result["hard_gaps"]) > 0


"""Determine whether students meet opportunity requirements."""

import pandas as pd


def _normalize(value):
    """Normalize a value for case-insensitive comparisons."""
    if value is None or pd.isna(value):
        return ""
    return str(value).strip().lower()


def _split_values(value):
    """Convert comma- or semicolon-separated values into a list."""
    if not value or pd.isna(value):
        return []
    return [
        item.strip().lower()
        for item in str(value).replace(";", ",").split(",")
        if item.strip()
    ]


def evaluate_eligibility(student, opportunity):
    """
    Evaluate a student's eligibility for one opportunity.

    Returns:
        Dictionary containing status, gaps, barriers, and explanation.
    """

    if isinstance(opportunity, pd.Series):
        opportunity = opportunity.to_dict()

    gaps = []
    hard_gaps = []
    closable_gaps = []

    def add_hard_gap(message):
        hard_gaps.append(message)
        gaps.append(message)

    def add_closable_gap(message):
        closable_gaps.append(message)
        gaps.append(message)

    # Education-level requirement
    required_education = _split_values(
        opportunity.get("education_levels")
    )
    student_education = _normalize(student.get("education_level"))

    if (
        required_education
        and "all" not in required_education
        and student_education
        and student_education not in required_education
    ):
        add_hard_gap("Education level does not meet the requirement")

    # Minimum GPA requirement
    minimum_gpa = opportunity.get("min_gpa")
    gpa_band = _normalize(student.get("gpa_band"))

    if minimum_gpa is not None and not pd.isna(minimum_gpa):
        gpa_ranges = {
            "below 2.0": (0.0, 1.99),
            "2.0–2.49": (2.0, 2.49),
            "2.5–2.99": (2.5, 2.99),
            "3.0–3.49": (3.0, 3.49),
            "3.5–4.0": (3.5, 4.0),
        }

        if gpa_band in gpa_ranges:
            upper_bound = gpa_ranges[gpa_band][1]
            if upper_bound < float(minimum_gpa):
                add_hard_gap("GPA is below the minimum requirement")

    # Field of study
    required_fields = _split_values(opportunity.get("fields"))
    student_field = _normalize(student.get("field"))

    if (
        required_fields
        and "all" not in required_fields
        and student_field
        and student_field not in required_fields
    ):
        add_hard_gap("Field of study does not match")

    
    # Location requirement
    required_location = _normalize(
        opportunity.get("location_requirement")
    )
    student_location = _normalize(student.get("location"))

    location_aliases = {
        "chicago": ["chicago", "illinois", "national"],
        "illinois": ["illinois", "national"],
        "illinois (outside chicago)": ["illinois", "national"],
        "other us location": ["national"],
    }

    accepted_locations = location_aliases.get(
        student_location,
        [student_location]
    )

    if (
        required_location
        and required_location not in ("all", "national", "remote")
        and student_location
        and not any(
            required_location == location
            or required_location in location
            for location in accepted_locations
        )
    ):
        add_hard_gap("Location requirement is not met")


    # Documentation requirements
    if opportunity.get("requires_fafsa") and _normalize(
        student.get("fafsa")
    ) == "no":
        add_closable_gap("FAFSA completion required")

    if opportunity.get("requires_essay") and _normalize(
        student.get("essay_readiness")
    ) == "no":
        add_closable_gap("Essay required")

    if opportunity.get("requires_transcript") and _normalize(
        student.get("transcript")
    ) == "no":
        add_closable_gap("Transcript required")

    recommendations = opportunity.get("recommendations_required", 0) or 0
    available_recommendations = student.get("recommendation_count")

    if (
        recommendations
        and available_recommendations is not None
        and int(available_recommendations) < int(recommendations)
    ):
        add_closable_gap("Additional recommendation required")

    # Determine final status
    if hard_gaps:
        status = "Not now"
    elif closable_gaps:
        status = "Near-eligible"
    else:
        status = "Eligible"

    return {
        "status": status,
        "gaps": gaps,
        "hard_gaps": hard_gaps,
        "closable_gaps": closable_gaps,
    }

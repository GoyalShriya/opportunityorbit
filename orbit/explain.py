
def explain_eligibility(status, gaps=None):
    """
    Generate a student-friendly explanation of an eligibility result.
    """
    gaps = gaps or []

    if status == "Eligible":
        return (
            "You appear to meet the listed eligibility requirements. "
            "Review the opportunity details and prepare your application."
        )

    if status == "Near-eligible":
        if gaps:
            gap_text = ", ".join(gaps)
            return (
                f"You may be a good fit, but a few requirements remain: "
                f"{gap_text}. Addressing these gaps could make you eligible."
            )

        return (
            "You are close to meeting the requirements. "
            "Review the remaining eligibility criteria."
        )

    if status == "Not now":
        if gaps:
            gap_text = ", ".join(gaps)
            return (
                f"You do not currently meet one or more requirements: "
                f"{gap_text}. Consider working on these areas before applying."
            )

        return (
            "You do not currently meet the opportunity's requirements. "
            "You may want to explore other opportunities."
        )

    return "Eligibility could not be determined. Please review the opportunity requirements."


def explain_barriers(barriers):
    """
    Convert identified barriers into actionable guidance.
    """
    if not barriers:
        return "No specific barriers were identified."

    guidance = {
        "Eligibility": "Review the opportunity's eligibility requirements.",
        "Documentation": "Gather the required documents before applying.",
        "Time": "Check whether the application workload fits your schedule.",
        "Cost": "Explore funding or lower-cost alternatives.",
        "Access": "Consider transportation, internet, or device limitations.",
        "Awareness": "Review the opportunity details and application process.",
    }

    explanations = []

    for barrier in barriers:
        explanations.append(
            guidance.get(
                barrier,
                f"Review this potential barrier: {barrier}."
            )
        )

    return " ".join(explanations)

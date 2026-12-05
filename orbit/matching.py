
"""Match student profiles with opportunities."""

import pandas as pd

from orbit.eligibility import evaluate_eligibility
from orbit.scoring import score_opportunities
from orbit.barrier_cost import calculate_barrier_cost


def match_opportunities(student, opportunities):
    """
    Evaluate all opportunities against a student profile.

    Returns a DataFrame containing each opportunity and its
    eligibility status and identified gaps.
    """
    if opportunities is None or opportunities.empty:
        return pd.DataFrame()

    results = []

    for _, opportunity in opportunities.iterrows():
        eligibility = evaluate_eligibility(student, opportunity)

        result = opportunity.to_dict()
        result["eligibility_status"] = eligibility["status"]
        result["gaps"] = eligibility["gaps"]
        result["hard_gaps"] = eligibility["hard_gaps"]
        result["closable_gaps"] = eligibility["closable_gaps"]

        results.append(result)

    return pd.DataFrame(results)


def get_recommended_opportunities(matched_opportunities):
    """
    Return opportunities that are eligible or near-eligible.
    """
    if matched_opportunities.empty:
        return pd.DataFrame()

    return matched_opportunities[
        matched_opportunities["eligibility_status"].isin(
            ["Eligible", "Near-eligible"]
        )
    ].copy()


def run_opportunity_analysis(student, opportunities, weights=None):
    """
    Run the complete student opportunity analysis.

    Returns:
        Dictionary containing matched opportunities,
        ranked recommendations, and barrier cost summary.
    """
    matched = match_opportunities(student, opportunities)

    if matched.empty:
        return {
            "matches": matched,
            "recommendations": matched,
            "barrier_cost": pd.DataFrame(),
        }

    recommendations = get_recommended_opportunities(matched)

    if not recommendations.empty:
        recommendations = score_opportunities(
            recommendations,
            weights=weights,
        )

    barrier_cost = calculate_barrier_cost(matched)

    return {
        "matches": matched,
        "recommendations": recommendations,
        "barrier_cost": barrier_cost,
    }


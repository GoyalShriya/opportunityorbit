
"""Calculate transparent OpportunityOrbit pathway scores."""

import pandas as pd


DEFAULT_WEIGHTS = {
    "expected_benefit": 0.35,
    "achievability": 0.35,
    "time": 0.15,
    "cost": 0.15,
}

STATUS_WEIGHTS = {
    "Eligible": 1.0,
    "Near-eligible": 0.6,
    "Not now": 0.0,
}


def normalize_series(series):
    """Normalize numeric values to a 0–1 range."""
    values = pd.to_numeric(series, errors="coerce").fillna(0)

    minimum = values.min()
    maximum = values.max()

    if maximum == minimum:
        return pd.Series(
            [1.0 if maximum > 0 else 0.0] * len(values),
            index=values.index,
        )

    return (values - minimum) / (maximum - minimum)


def score_opportunities(opportunities, weights=None):
    """
    Calculate transparent pathway scores for matched opportunities.

    Expected benefit for scholarships and grants uses award_amount_usd.
    For internships and training, supply expected_benefit_usd after
    calculating the stipend and estimated wage gain.

    Optional input columns:
        time_fit, cost_fit, access_fit

    These represent fit factors between 0 and 1. They default to 1
    until the corresponding barrier calculations are implemented.
    """
    if opportunities is None or opportunities.empty:
        return pd.DataFrame()

    weights = weights or DEFAULT_WEIGHTS.copy()

    if set(weights) != set(DEFAULT_WEIGHTS):
        raise ValueError("Weights must contain all four scoring components.")

    if any(value < 0 for value in weights.values()):
        raise ValueError("Scoring weights cannot be negative.")

    if not abs(sum(weights.values()) - 1.0) < 0.000001:
        raise ValueError("Scoring weights must add up to 1.0.")

    results = opportunities.copy()

    # Expected benefit
    if "expected_benefit_usd" not in results.columns:
        results["expected_benefit_usd"] = 0.0

        grant_types = ["scholarship", "grant"]
        is_grant = results["type"].astype(str).str.lower().isin(grant_types)

        results.loc[is_grant, "expected_benefit_usd"] = (
            pd.to_numeric(
                results.loc[is_grant, "award_amount_usd"],
                errors="coerce",
            ).fillna(0)
        )

    results["benefit_component"] = normalize_series(
        results["expected_benefit_usd"]
    )

    # Achievability
    status_factor = results["eligibility_status"].map(
        STATUS_WEIGHTS
    ).fillna(0)

    time_fit = pd.to_numeric(
        results.get("time_fit", 1.0), errors="coerce"
    )
    cost_fit = pd.to_numeric(
        results.get("cost_fit", 1.0), errors="coerce"
    )
    access_fit = pd.to_numeric(
        results.get("access_fit", 1.0), errors="coerce"
    )

    results["achievability_component"] = (
        status_factor
        * time_fit
        * cost_fit
        * access_fit
    ).clip(0, 1)

    # Lower application time is better
    application_hours = pd.to_numeric(
        results.get("application_hours_est", 0),
        errors="coerce",
    )
    results["time_component"] = 1 - normalize_series(
        application_hours
    )

    # Lower participation cost is better
    participation_cost = pd.to_numeric(
        results.get("cost_to_participate_usd", 0),
        errors="coerce",
    )
    results["cost_component"] = 1 - normalize_series(
        participation_cost
    )

    # Weighted pathway score, expressed from 0 to 100
    results["pathway_score"] = 100 * (
        weights["expected_benefit"] * results["benefit_component"]
        + weights["achievability"] * results["achievability_component"]
        + weights["time"] * results["time_component"]
        + weights["cost"] * results["cost_component"]
    )

    results["why_this"] = results.apply(
        lambda row: (
            f"Benefit: {row['benefit_component']:.0%}; "
            f"Achievability: {row['achievability_component']:.0%}; "
            f"Time fit: {row['time_component']:.0%}; "
            f"Cost fit: {row['cost_component']:.0%}."
        ),
        axis=1,
    )

    return results.sort_values(
        "pathway_score",
        ascending=False,
    ).reset_index(drop=True)


"""Estimate barriers and calculate their opportunity costs."""

import pandas as pd


BARRIER_KEYWORDS = {
    "Documentation": [
        "fafsa",
        "transcript",
        "recommendation",
        "essay",
    ],
    "Time": ["time"],
    "Cost": ["cost", "fee", "budget"],
    "Access": [
        "transportation",
        "caregiving",
        "internet",
        "device",
    ],
}


def identify_barrier(gap):
    """Map an eligibility gap to its barrier category."""
    gap_text = str(gap).lower()

    for barrier, keywords in BARRIER_KEYWORDS.items():
        if any(keyword in gap_text for keyword in keywords):
            return barrier

    return "Eligibility"


def calculate_barrier_cost(opportunities):
    """
    Calculate expected benefit unlocked by resolving each barrier.

    Only Near-eligible opportunities are included.
    An opportunity is counted only when all its remaining gaps
    belong to one barrier category.

    Returns:
        DataFrame with barrier, opportunity_count, and
        expected_benefit_usd columns.
    """
    if opportunities is None or opportunities.empty:
        return pd.DataFrame(
            columns=[
                "barrier",
                "opportunity_count",
                "expected_benefit_usd",
            ]
        )

    required_columns = {
        "eligibility_status",
        "gaps",
    }

    missing = required_columns - set(opportunities.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    records = []

    for _, opportunity in opportunities.iterrows():

        if opportunity["eligibility_status"] != "Near-eligible":
            continue

        gaps = opportunity["gaps"]

        if not isinstance(gaps, (list, tuple)) or not gaps:
            continue

        # An opportunity must have exactly one distinct remaining gap.
        unique_gaps = {
            str(gap).strip().lower()
            for gap in gaps
            if str(gap).strip()
        }

        if len(unique_gaps) != 1:
            continue

        barrier = identify_barrier(next(iter(unique_gaps)))

        benefit = opportunity.get("expected_benefit_usd")

        if benefit is None or pd.isna(benefit):
            benefit = opportunity.get("award_amount_usd", 0)

        benefit = pd.to_numeric(
            benefit,
            errors="coerce",
        )

        if pd.isna(benefit) or benefit < 0:
            benefit = 0

        records.append({
            "barrier": barrier,
            "opportunity_id": opportunity.get("opportunity_id"),
            "expected_benefit_usd": float(benefit),
        })

    if not records:
        return pd.DataFrame(
            columns=[
                "barrier",
                "opportunity_count",
                "expected_benefit_usd",
            ]
        )

    detail = pd.DataFrame(records)

    summary = (
        detail.groupby("barrier")
        .agg(
            opportunity_count=("opportunity_id", "count"),
            expected_benefit_usd=(
                "expected_benefit_usd",
                "sum",
            ),
        )
        .reset_index()
    )

    return summary.sort_values(
        "expected_benefit_usd",
        ascending=False,
    ).reset_index(drop=True)

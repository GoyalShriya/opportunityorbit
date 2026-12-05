
import pandas as pd

from orbit.barrier_cost import (
    calculate_barrier_cost,
    identify_barrier,
)


def test_fafsa_barrier_cost():
    df = pd.DataFrame([
        {
            "opportunity_id": "001",
            "eligibility_status": "Near-eligible",
            "gaps": ["FAFSA completion required"],
            "award_amount_usd": 5000,
        },
        {
            "opportunity_id": "002",
            "eligibility_status": "Near-eligible",
            "gaps": ["FAFSA completion required"],
            "award_amount_usd": 3000,
        },
    ])

    result = calculate_barrier_cost(df)

    assert result.iloc[0]["opportunity_count"] == 2
    assert result.iloc[0]["expected_benefit_usd"] == 8000


def test_multiple_gaps_are_excluded():
    df = pd.DataFrame([
        {
            "opportunity_id": "003",
            "eligibility_status": "Near-eligible",
            "gaps": [
                "Missing recommendation",
                "Essay required",
            ],
            "award_amount_usd": 2000,
        },
    ])

    result = calculate_barrier_cost(df)

    assert result.empty


def test_eligible_opportunities_are_excluded():
    df = pd.DataFrame([
        {
            "opportunity_id": "004",
            "eligibility_status": "Eligible",
            "gaps": [],
            "award_amount_usd": 4000,
        },
    ])

    result = calculate_barrier_cost(df)

    assert result.empty


def test_barrier_identification():
    assert identify_barrier("FAFSA completion required") == "Documentation"
    assert identify_barrier("Transportation unavailable") == "Access"
    assert identify_barrier("Application fee too high") == "Cost"


def test_empty_dataframe():
    result = calculate_barrier_cost(pd.DataFrame())

    assert result.empty



import pandas as pd
import pytest

from orbit.scoring import score_opportunities, DEFAULT_WEIGHTS


def sample_opportunities():
    return pd.DataFrame([
        {
            "name": "Scholarship A",
            "type": "scholarship",
            "award_amount_usd": 5000,
            "application_hours_est": 2,
            "cost_to_participate_usd": 0,
            "eligibility_status": "Eligible",
        },
        {
            "name": "Scholarship B",
            "type": "scholarship",
            "award_amount_usd": 1000,
            "application_hours_est": 5,
            "cost_to_participate_usd": 50,
            "eligibility_status": "Near-eligible",
        },
    ])


def test_scoring_returns_pathway_scores():
    result = score_opportunities(sample_opportunities())

    assert "pathway_score" in result.columns
    assert len(result) == 2


def test_higher_benefit_opportunity_ranks_first():
    result = score_opportunities(sample_opportunities())

    assert result.iloc[0]["name"] == "Scholarship A"


def test_scores_are_between_zero_and_100():
    result = score_opportunities(sample_opportunities())

    assert result["pathway_score"].between(0, 100).all()


def test_invalid_weights_are_rejected():
    invalid_weights = {
        "expected_benefit": 0.5,
        "achievability": 0.5,
        "time": 0.5,
        "cost": 0.5,
    }

    with pytest.raises(ValueError):
        score_opportunities(
            sample_opportunities(),
            weights=invalid_weights,
        )


def test_default_weights_add_up_to_one():
    assert sum(DEFAULT_WEIGHTS.values()) == pytest.approx(1.0)

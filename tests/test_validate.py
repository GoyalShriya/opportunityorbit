
import pandas as pd

from orbit.validate import validate_opportunities


def valid_opportunity():
    return {
        "opportunity_id": "OPP001",
        "name": "Community Scholarship",
        "provider": "Example Foundation",
        "url": "https://example.org/scholarship",
        "type": "scholarship",
        "deadline": "2027-03-01",
        "award_amount_usd": 1000,
        "stipend_or_hourly_wage": None,
        "cost_to_participate_usd": 0,
        "application_hours_est": 2,
        "min_gpa": 2.5,
        "education_levels": "Undergraduate",
        "fields": "All",
        "location_requirement": "Illinois",
        "open_regardless_of_citizenship": True,
        "requires_fafsa": False,
        "requires_essay": False,
        "requires_transcript": True,
        "recommendations_required": 0,
        "first_gen_or_income_priority": False,
        "target_occupation_soc": "",
        "source_checked_date": "2026-12-01",
    }


def test_valid_opportunity_passes():
    df = pd.DataFrame([valid_opportunity()])

    result = validate_opportunities(df)

    assert result["valid"] is True
    assert result["errors"] == []


def test_duplicate_opportunity_id_fails():
    opportunity = valid_opportunity()
    df = pd.DataFrame([opportunity, opportunity])

    result = validate_opportunities(df)

    assert result["valid"] is False
    assert any("duplicate" in error.lower() for error in result["errors"])


def test_missing_required_column_fails():
    df = pd.DataFrame([{"name": "Community Scholarship"}])

    result = validate_opportunities(df)

    assert result["valid"] is False
    assert len(result["errors"]) > 0

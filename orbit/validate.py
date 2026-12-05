
import pandas as pd

REQUIRED_COLUMNS = [
    "opportunity_id",
    "name",
    "provider",
    "url",
    "type",
    "deadline",
    "award_amount_usd",
    "stipend_or_hourly_wage",
    "cost_to_participate_usd",
    "application_hours_est",
    "min_gpa",
    "education_levels",
    "fields",
    "location_requirement",
    "open_regardless_of_citizenship",
    "requires_fafsa",
    "requires_essay",
    "requires_transcript",
    "recommendations_required",
    "first_gen_or_income_priority",
    "target_occupation_soc",
    "source_checked_date",
]

ALLOWED_TYPES = {
    "scholarship",
    "grant",
    "internship",
    "apprenticeship",
    "training",
}


def validate_opportunities(df):
    errors = []

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        return {
            "valid": False,
            "errors": [
                f"Missing required columns: {', '.join(missing_columns)}"
            ],
        }

    # Check duplicate IDs
    duplicates = df[
        df["opportunity_id"].duplicated(keep=False)
    ]

    for idx in duplicates.index:
        errors.append(
            f"Row {idx + 2}: Duplicate opportunity ID"
        )

    # Check required text fields
    required_values = [
        "opportunity_id",
        "name",
        "provider",
        "url",
        "type",
    ]

    for column in required_values:
        missing = df[
            df[column].isna() |
            (df[column].astype(str).str.strip() == "")
        ]

        for idx in missing.index:
            errors.append(
                f"Row {idx + 2}: Missing {column}"
            )

    # Check category
    for idx, value in df["type"].items():
        if pd.notna(value) and str(value).lower() not in ALLOWED_TYPES:
            errors.append(
                f"Row {idx + 2}: Invalid opportunity type: {value}"
            )

    # Check numeric fields
    numeric_columns = [
        "award_amount_usd",
        "stipend_or_hourly_wage",
        "cost_to_participate_usd",
        "application_hours_est",
        "min_gpa",
        "recommendations_required",
    ]

    for column in numeric_columns:
        values = pd.to_numeric(df[column], errors="coerce")

        invalid = df[column].notna() & values.isna()

        for idx in df[invalid].index:
            errors.append(
                f"Row {idx + 2}: {column} must be numeric"
            )

        negative = values < 0

        for idx in df[negative.fillna(False)].index:
            errors.append(
                f"Row {idx + 2}: {column} cannot be negative"
            )

    # Check dates
    for column in ["deadline", "source_checked_date"]:
        dates = pd.to_datetime(df[column], errors="coerce")

        invalid = (
            df[column].notna()
            & (df[column].astype(str).str.strip() != "")
            & dates.isna()
        )

        for idx in df[invalid].index:
            errors.append(
                f"Row {idx + 2}: Invalid date in {column}"
            )

    return {
        "valid": len(errors) == 0,
        "errors": errors,
    }

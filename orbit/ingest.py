
from pathlib import Path
import pandas as pd

from orbit.validate import validate_opportunities


PROJECT_ROOT = Path(__file__).resolve().parent.parent
SEED_FILE = PROJECT_ROOT / "data" / "opportunities.csv"


def read_opportunities(uploaded_file):
    """
    Read an uploaded CSV or Excel file.

    Returns:
        DataFrame containing the uploaded opportunities.
    """
    if uploaded_file is None:
        raise ValueError("Please upload a CSV or Excel file.")

    filename = uploaded_file.name.lower()

    try:
        if filename.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        elif filename.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)
        else:
            raise ValueError(
                "Unsupported file format. Please upload a CSV or Excel file."
            )

    except Exception as error:
        raise ValueError(f"Could not read the uploaded file: {error}") from error

    return df


def load_seed_opportunities():
    """
    Load the built-in opportunity catalog.
    """
    if not SEED_FILE.exists():
        raise FileNotFoundError(
            f"Opportunity catalog not found: {SEED_FILE}"
        )

    return pd.read_csv(SEED_FILE)


def ingest_opportunities(uploaded_file):
    """
    Read and validate an uploaded opportunity file.

    Returns:
        A dictionary containing:
        - data: validated DataFrame, or None
        - valid: validation status
        - errors: list of validation errors
    """
    try:
        df = read_opportunities(uploaded_file)

        validation = validate_opportunities(df)

        if not validation["valid"]:
            return {
                "data": None,
                "valid": False,
                "errors": validation["errors"],
            }

        return {
            "data": df,
            "valid": True,
            "errors": [],
        }

    except (ValueError, FileNotFoundError) as error:
        return {
            "data": None,
            "valid": False,
            "errors": [str(error)],
        }

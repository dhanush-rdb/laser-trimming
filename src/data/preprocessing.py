"""
Description:
    Handles data cleaning and preprocessing steps.

Notes:
    - All missing value handling must be consistent
    - Changes here affect entire pipeline
"""

import pandas as pd


def clean_data(data: dict) -> pd.DataFrame:
    """
    Clean and preprocess raw data.

    Args:
        data (dict): Raw datasets

    Returns:
        pd.DataFrame: Cleaned dataset
    """
    df = data.get("laser", pd.DataFrame()).copy()

    if df.empty:
        print("Warning: Laser dataset is empty")

    # Placeholder cleaning logic
    df = df.fillna(method="ffill")

    return df

"""
Description:
    Handles cleaning and preprocessing of the Laser dataset.

Notes:
    - Cleans only the Laser dataset.
    - Output will be used by the feature engineering and modeling pipeline.
"""

import pandas as pd


def clean_data(data: dict) -> pd.DataFrame:
    """
    Clean and preprocess the Laser dataset.

    Args:
        data (dict): Dictionary containing all loaded datasets.

    Returns:
        pd.DataFrame: Cleaned Laser dataset.
    """

    # Get Laser dataset
    laser_df = data.get("laser", pd.DataFrame()).copy()

    if laser_df.empty:
        raise ValueError("Laser dataset is empty or was not loaded.")

    # -----------------------------
    # Basic Cleaning
    # -----------------------------

    # Remove duplicate rows
    laser_df = laser_df.drop_duplicates()

    # Remove rows where all values are missing
    laser_df = laser_df.dropna(how="all")

    # Standardize column names
    laser_df.columns = laser_df.columns.str.strip().str.upper()

    # Remove leading/trailing spaces from string columns
    object_cols = laser_df.select_dtypes(include="object").columns
    laser_df[object_cols] = laser_df[object_cols].apply(lambda x: x.str.strip())

    # Reset index
    laser_df = laser_df.reset_index(drop=True)

    return laser_df

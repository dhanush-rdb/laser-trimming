"""
Description:
    Loads all raw datasets and standardizes column names.

Notes:
    - This is the ONLY place where raw data should be loaded
"""

import pandas as pd
from src.utils.config import DATA_RAW


def load_all_data() -> dict:
    """
    Load all datasets from raw folder.

    Returns:
        dict: Dictionary containing all loaded datasets
    """
    data = {}

    try:
        data["laser"] = pd.read_excel(f"{DATA_RAW}/Laser.xlsx")
        data["selektion"] = pd.read_excel(f"{DATA_RAW}/Selektion.xls")
        data["sputter"] = pd.read_excel(f"{DATA_RAW}/Sputtern.xls")
    except Exception as e:
        print(f"Error loading data: {e}")

    # Standardize column names
    for key in data:
        data[key].columns = data[key].columns.str.lower().str.strip()

    return data

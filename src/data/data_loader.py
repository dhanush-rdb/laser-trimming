"""
Description:
    Loads all raw datasets from the JUMO manufacturing process and standardizes column names.
    Handles Excel multi-sheet structures and provides error logging.

Notes:
    - This is the ONLY place where raw data should be loaded.
    - Implements standardized cleaning for all 8 project files.
"""

import pandas as pd
import logging
import os
from src.utils.config import DATA_RAW

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def load_all_data() -> dict:
    """
    Load all 8 datasets from the raw folder and standardize formats.

    Returns:
        dict: Dictionary containing DataFrames for Laser, Selektion, Sputtern,
              Substrate, Teilenummer, Fertigungsauftrag, and Siebdruck.
    """
    # Mapping internal keys to exact filenames
    file_map = {
        "laser": "Laser.xlsx",
        "selektion": "Selektion.xls",
        "sputter": "Sputtern.xls",
        "substrate": "Substrate.xls",
        "teilenummer": "Teilenummer.xls",
        "fertigungsauftrag": "Fertigungsauftrag.xls",
        "siebdruck": "Siebdruck.xls",
        "siebdruck_cl": "Siebdruck_cl.xls",
    }

    data = {}

    for key, filename in file_map.items():
        file_path = os.path.join(DATA_RAW, filename)

        if not os.path.exists(file_path):
            logger.warning(f"File not found: {filename}. Skipping...")
            continue

        try:
            # We load the primary data sheet (index 0).
            df = pd.read_excel(file_path, sheet_name=0)

            # Standardize column names
            df.columns = df.columns.str.lower().str.strip()

            data[key] = df
            logger.info(f"Successfully loaded {filename} with shape {df.shape}")

        except Exception as e:
            logger.error(f"Failed to load {filename}: {str(e)}")

    return data


if __name__ == "__main__":
    # Test script for the team
    all_datasets = load_all_data()
    print(f"\nTotal datasets loaded: {len(all_datasets)}")

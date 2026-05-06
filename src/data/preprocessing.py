"""
Description:
    Handles data cleaning and preprocessing steps.

Notes:
    - All missing value handling must be consistent
    - Changes here affect entire pipeline
"""

import pandas as pd
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess raw dataset.

    Args:
        df (pd.DataFrame): Raw dataset

    Returns:
        pd.DataFrame: Cleaned dataset
    """

    if df.empty:
        logger.warning("Input DataFrame is empty")

    # 1. Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # 2. Remove duplicates
    df = df.drop_duplicates()

    # 3. Handle missing values (simple strategy for now)
    df = df.dropna()

    logger.info(f"Data cleaned successfully. Final shape: {df.shape}")

    return df


def save_processed(df: pd.DataFrame, output_path: str) -> None:
    """
    Save processed dataset to disk.

    Args:
        df (pd.DataFrame): Cleaned dataset
        output_path (str): Path to save the processed file
    """
    try:
        df.to_csv(output_path, index=False)
        logger.info(f"Processed data saved to {output_path}")
    except Exception as e:
        logger.error(f"Failed to save processed data: {str(e)}")


if __name__ == "__main__":
    # Example test run (can be removed in production)
    sample_df = pd.DataFrame({"A": [1, 1, None], "B": [2, 2, 3]})
    cleaned_df = clean_data(sample_df)
    save_processed(cleaned_df, "data/processed/sample_cleaned.csv")

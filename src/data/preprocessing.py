"""
Description:
    Handles data cleaning, preprocessing, and dataset integration steps.

Notes:
    - All missing value handling must be consistent.
    - Do NOT drop all missing values automatically for this project.
    - This module builds the first unified dataset:
        Fertigungsauftrag + Teilenummer + Substrate
"""

import os
import logging
import pandas as pd

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names.

    Args:
        df (pd.DataFrame): Input dataset.

    Returns:
        pd.DataFrame: Dataset with standardized column names.
    """
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()
    return df


def clean_data(df: pd.DataFrame, drop_missing: bool = False) -> pd.DataFrame:
    """
    Clean and preprocess raw dataset.

    Important:
        By default, missing values are NOT dropped because in this project
        many missing values can mean "not applicable" instead of corrupted data.

    Args:
        df (pd.DataFrame): Raw dataset.
        drop_missing (bool): If True, drop rows with missing values.
                             Default is False.

    Returns:
        pd.DataFrame: Cleaned dataset.
    """
    if df.empty:
        logger.warning("Input DataFrame is empty")
        return df

    df = standardize_columns(df)

    before_duplicates = len(df)
    df = df.drop_duplicates()
    after_duplicates = len(df)

    logger.info(
        f"Removed {before_duplicates - after_duplicates} duplicate rows. "
        f"Shape after duplicate removal: {df.shape}"
    )

    if drop_missing:
        before_missing = len(df)
        df = df.dropna()
        after_missing = len(df)

        logger.warning(
            f"Dropped {before_missing - after_missing} rows with missing values. "
            f"Final shape: {df.shape}"
        )
    else:
        logger.info(
            "Missing values were kept. This is intentional for the laser trimming project."
        )

    return df


def _check_required_columns(
    df: pd.DataFrame, required_columns: list[str], dataset_name: str
) -> None:
    """
    Check whether required columns exist in a DataFrame.

    Args:
        df (pd.DataFrame): Dataset to check.
        required_columns (list[str]): Required column names.
        dataset_name (str): Name of the dataset for logging.

    Raises:
        KeyError: If required columns are missing.
    """
    missing_columns = [col for col in required_columns if col not in df.columns]

    if missing_columns:
        raise KeyError(
            f"Missing required columns in {dataset_name}: {missing_columns}"
        )


def _add_prefix_except(
    df: pd.DataFrame, prefix: str, exclude_columns: list[str]
) -> pd.DataFrame:
    """
    Add prefix to columns except selected join columns.

    Args:
        df (pd.DataFrame): Input dataset.
        prefix (str): Prefix to add.
        exclude_columns (list[str]): Columns that should not receive prefix.

    Returns:
        pd.DataFrame: Dataset with prefixed columns.
    """
    return df.rename(
        columns=lambda col: f"{prefix}{col}" if col not in exclude_columns else col
    )


def build_unified_fa_tn_substrate(
    data: dict,
    remove_unlinked_substrates: bool = True,
) -> pd.DataFrame:
    """
    Build unified dataset by merging:
        Fertigungsauftrag + Teilenummer + Substrate

    Merge logic:
        Fertigungsauftrag[teilenummer_id] -> Teilenummer[teilenummer_id]
        Fertigungsauftrag[fa_id]          -> Substrate[fa_id]

    Args:
        data (dict): Dictionary returned by load_all_data().
        remove_unlinked_substrates (bool): If True, remove Substrate rows
                                           where fa_id == -1 before merging.

    Returns:
        pd.DataFrame: Unified dataset.
    """

    required_datasets = ["fertigungsauftrag", "teilenummer", "substrate"]

    for key in required_datasets:
        if key not in data:
            raise KeyError(
                f"Dataset '{key}' is missing. "
                f"Available datasets: {list(data.keys())}"
            )

    # Load from dictionary
    fa = clean_data(data["fertigungsauftrag"], drop_missing=False)
    tn = clean_data(data["teilenummer"], drop_missing=False)
    sub = clean_data(data["substrate"], drop_missing=False)

    # Required join columns
    _check_required_columns(
        fa,
        ["fa_id", "teilenummer_id"],
        "fertigungsauftrag",
    )
    _check_required_columns(
        tn,
        ["teilenummer_id"],
        "teilenummer",
    )
    _check_required_columns(
        sub,
        ["fa_id"],
        "substrate",
    )

    logger.info(f"Fertigungsauftrag shape before merge: {fa.shape}")
    logger.info(f"Teilenummer shape before merge: {tn.shape}")
    logger.info(f"Substrate shape before merge: {sub.shape}")

    # Prefix columns to make final dataset readable
    # Keep join keys without prefix
    fa_pref = _add_prefix_except(
        fa,
        prefix="fa_",
        exclude_columns=["fa_id", "teilenummer_id"],
    )

    tn_pref = _add_prefix_except(
        tn,
        prefix="tn_",
        exclude_columns=["teilenummer_id"],
    )

    sub_pref = _add_prefix_except(
        sub,
        prefix="sub_",
        exclude_columns=["fa_id"],
    )

    # Remove Substrate rows with fa_id = -1
    # These cannot be connected to Fertigungsauftrag.
    if remove_unlinked_substrates:
        before_filter = len(sub_pref)

        sub_pref = sub_pref[
            sub_pref["fa_id"].astype(str).str.strip() != "-1"
        ].copy()

        after_filter = len(sub_pref)

        logger.info(
            f"Removed {before_filter - after_filter} substrate rows with fa_id = -1. "
            f"Remaining substrate rows: {after_filter}"
        )

    # Merge Fertigungsauftrag + Teilenummer
    fa_tn = fa_pref.merge(
        tn_pref,
        on="teilenummer_id",
        how="left",
        validate="many_to_one",
        indicator="merge_fa_tn",
    )

    logger.info(f"Shape after Fertigungsauftrag + Teilenummer merge: {fa_tn.shape}")
    logger.info(
        "Fertigungsauftrag + Teilenummer merge result:\n"
        f"{fa_tn['merge_fa_tn'].value_counts(dropna=False)}"
    )

    # Merge with Substrate
    unified = fa_tn.merge(
        sub_pref,
        on="fa_id",
        how="left",
        validate="one_to_many",
        indicator="merge_substrate",
    )

    logger.info(f"Shape after adding Substrate: {unified.shape}")
    logger.info(
        "Substrate merge result:\n"
        f"{unified['merge_substrate'].value_counts(dropna=False)}"
    )

    return unified


def save_processed(df: pd.DataFrame, output_path: str) -> None:
    """
    Save processed dataset to disk.

    Supports:
        - .csv
        - .xlsx

    Args:
        df (pd.DataFrame): Processed dataset.
        output_path (str): Path to save the processed file.
    """
    try:
        output_dir = os.path.dirname(output_path)

        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        file_extension = os.path.splitext(output_path)[1].lower()

        if file_extension == ".xlsx":
            df.to_excel(output_path, index=False)
        elif file_extension == ".csv":
            df.to_csv(output_path, index=False)
        else:
            raise ValueError(
                "Unsupported file type. Use either '.csv' or '.xlsx'."
            )

        logger.info(f"Processed data saved to {output_path}")

    except Exception as e:
        logger.error(f"Failed to save processed data: {str(e)}")
        raise


if __name__ == "__main__":
    """
    Example test run.

    Run this from the project root:
        python src/data/preprocessing.py
    """

    try:
        from src.data.data_loader import load_all_data
    except ImportError:
        from data_loader import load_all_data

    all_datasets = load_all_data()

    unified_df = build_unified_fa_tn_substrate(
        all_datasets,
        remove_unlinked_substrates=True,
    )

    save_processed(
        unified_df,
        output_path="data/processed/unified_fa_tn_substrate.xlsx",
    )

    print(f"Unified dataset shape: {unified_df.shape}")

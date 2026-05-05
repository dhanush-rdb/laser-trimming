"""
Description:
    Central configuration file for paths and constants used across the project.

Notes:
    - Update paths here instead of hardcoding in multiple files
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

DATA_RAW = os.path.join(BASE_DIR, "data", "raw")
DATA_PROCESSED = os.path.join(BASE_DIR, "data", "processed")

MODEL_DIR = os.path.join(BASE_DIR, "models")

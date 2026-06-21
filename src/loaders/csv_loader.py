import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_csv(file_path: str) -> pd.DataFrame:
    """Loads a CSV file into a Pandas DataFrame."""
    try:
        logger.info(f"Loading CSV from {file_path}")
        return pd.read_csv(file_path)
    except Exception as e:
        logger.error(f"Failed to load CSV {file_path}: {e}")
        return pd.DataFrame()

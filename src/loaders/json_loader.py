import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_json(file_path: str) -> pd.DataFrame:
    """Loads a JSON file into a Pandas DataFrame."""
    try:
        logger.info(f"Loading JSON from {file_path}")
        return pd.read_json(file_path)
    except Exception as e:
        logger.error(f"Failed to load JSON {file_path}: {e}")
        return pd.DataFrame()

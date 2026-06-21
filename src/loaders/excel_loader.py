import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_xlsx(file_path: str) -> pd.DataFrame:
    """Loads an Excel (.xlsx) file into a Pandas DataFrame."""
    try:
        logger.info(f"Loading Excel from {file_path}")
        return pd.read_excel(file_path, engine='openpyxl')
    except Exception as e:
        logger.error(f"Failed to load Excel {file_path}: {e}")
        return pd.DataFrame()

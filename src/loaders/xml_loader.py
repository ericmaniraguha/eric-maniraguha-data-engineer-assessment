import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_xml(file_path: str) -> pd.DataFrame:
    """Loads an XML file into a Pandas DataFrame."""
    try:
        logger.info(f"Loading XML from {file_path}")
        return pd.read_xml(file_path)
    except Exception as e:
        logger.error(f"Failed to load XML {file_path}: {e}")
        return pd.DataFrame()

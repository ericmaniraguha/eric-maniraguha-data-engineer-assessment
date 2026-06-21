import os
import logging
from src.loaders.csv_loader import load_csv
from src.loaders.json_loader import load_json
from src.loaders.excel_loader import load_xlsx
from src.loaders.xml_loader import load_xml

logger = logging.getLogger(__name__)

def load_all_raw_data(raw_data_dir: str) -> dict:
    """
    Scans the raw data directory, detects file types by extension,
    and loads them into a dictionary of DataFrames using dedicated loaders.
    """
    datasets = {}
    
    if not os.path.exists(raw_data_dir):
        logger.warning(f"Directory not found: {raw_data_dir}")
        return datasets
        
    for root, _, files in os.walk(raw_data_dir):
        for file in files:
            file_path = os.path.join(root, file)
            file_name = file.lower()
            
            if file_name.endswith('.csv'):
                datasets['globaltech_hris'] = load_csv(file_path)
            elif file_name.endswith('.json'):
                datasets['acquiredco_api'] = load_json(file_path)
            elif file_name.endswith('.xlsx'):
                datasets['payroll_data'] = load_xlsx(file_path)
            elif file_name.endswith('.xml'):
                datasets['benefits_enrollment'] = load_xml(file_path)
            else:
                logger.info(f"Skipping unsupported file type: {file}")
                
    return datasets

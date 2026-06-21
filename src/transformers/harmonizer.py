import pandas as pd
import logging

logger = logging.getLogger(__name__)

def harmonize_acquiredco(df: pd.DataFrame) -> pd.DataFrame:
    """Flattens and harmonizes the AcquiredCo API dataset."""
    if df.empty or 'employees' not in df.columns:
        logger.warning("AcquiredCo dataset is empty or missing 'employees' column.")
        return pd.DataFrame()
        
    records = df['employees'].tolist()
    # json_normalize flattens nested dictionaries
    flat_df = pd.json_normalize(records)
    
    # Map to GlobalTech schema
    mapped_df = pd.DataFrame({
        'employee_id': flat_df.get('employee_identifier'),
        'first_name': flat_df.get('name.first'),
        'last_name': flat_df.get('name.last'),
        'email': flat_df.get('contact.email'),
        'department': flat_df.get('assignment.department'),
        'job_title': flat_df.get('assignment.role'),
        'hire_date': flat_df.get('assignment.hire_timestamp'),
        'country': flat_df.get('assignment.location'),
        'employment_type': flat_df.get('employment.type'),
        'manager_id': flat_df.get('manager_employee_id')
    })
    
    # Standardize data types where possible
    # Convert hire_date to a standard datetime format, keeping it as string for output if needed, or proper datetime
    mapped_df['hire_date'] = pd.to_datetime(mapped_df['hire_date'], errors='coerce')
    
    mapped_df['source'] = 'AcquiredCo'
    return mapped_df

def harmonize_globaltech(df: pd.DataFrame) -> pd.DataFrame:
    """Prepares the GlobalTech HRIS dataset."""
    if df.empty:
        logger.warning("GlobalTech dataset is empty.")
        return pd.DataFrame()
        
    mapped_df = df.copy()
    mapped_df['hire_date'] = pd.to_datetime(mapped_df['hire_date'], errors='coerce')
    mapped_df['source'] = 'GlobalTech'
    return mapped_df

def harmonize_employee_data(datasets: dict) -> pd.DataFrame:
    """
    Takes the raw datasets dictionary, extracts globaltech_hris and acquiredco_api,
    harmonizes their schemas, and concatenates them.
    """
    logger.info("Starting schema harmonization...")
    
    globaltech = datasets.get('globaltech_hris', pd.DataFrame())
    acquiredco = datasets.get('acquiredco_api', pd.DataFrame())
    
    gt_mapped = harmonize_globaltech(globaltech)
    acq_mapped = harmonize_acquiredco(acquiredco)
    
    combined_df = pd.concat([gt_mapped, acq_mapped], ignore_index=True)
    
    # Standardize employee_id to string to avoid mixed types
    combined_df['employee_id'] = combined_df['employee_id'].astype(str)
    
    logger.info(f"Harmonization complete. Combined shape: {combined_df.shape}")
    return combined_df

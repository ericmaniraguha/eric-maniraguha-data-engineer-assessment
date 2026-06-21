import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

# Standard mapping for common departments
DEPARTMENT_MAPPING = {
    'hr': 'Human Resources',
    'human resources': 'Human Resources',
    'people': 'Human Resources',
    'r&d': 'Research and Development',
    'research & development': 'Research and Development',
    'research': 'Research and Development',
    'eng': 'Engineering',
    'engineering': 'Engineering',
    'software engineering': 'Engineering',
    'sales': 'Sales',
    'mkt': 'Marketing',
    'marketing': 'Marketing',
    'product': 'Product',
    'product management': 'Product',
    'finance': 'Finance',
    'fin': 'Finance',
    'accounting': 'Finance'
}

# Simplified fallback exchange rates to USD
EXCHANGE_RATES_TO_USD = {
    'USD': 1.0,
    'EUR': 1.10,
    'GBP': 1.25,
    'CAD': 0.74,
    'AUD': 0.65,
    'MXN': 0.058
}

def standardize_departments(df: pd.DataFrame, col_name: str = 'department') -> pd.DataFrame:
    """Standardizes department names to a canonical list."""
    if df.empty or col_name not in df.columns:
        return df
        
    logger.info("Standardizing departments...")
    df_out = df.copy()
    
    # Lowercase and strip for consistent matching
    clean_depts = df_out[col_name].astype(str).str.lower().str.strip()
    
    # Map using dictionary, fallback to title-cased original if not found
    df_out[col_name] = clean_depts.map(DEPARTMENT_MAPPING).fillna(df_out[col_name].astype(str).str.title())
    
    return df_out

def clean_salary_value(val: str) -> float:
    """Removes currency symbols and commas from salary string."""
    if pd.isna(val):
        return np.nan
    val_str = str(val).replace(',', '').replace('$', '').replace('€', '').replace('£', '').strip()
    try:
        return float(val_str)
    except ValueError:
        return np.nan

def normalize_salaries(payroll_df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalizes base salaries in the payroll dataset to Annual USD.
    """
    if payroll_df.empty:
        logger.warning("Payroll dataset is empty.")
        return payroll_df
        
    logger.info("Normalizing salaries...")
    df_out = payroll_df.copy()
    
    # Clean the base_salary string to float
    df_out['base_salary_clean'] = df_out['base_salary'].apply(clean_salary_value)
    
    # Annualize based on frequency
    def annualize(row):
        salary = row['base_salary_clean']
        freq = str(row.get('pay_frequency', '')).lower()
        
        if pd.isna(salary):
            return np.nan
            
        if freq in ['annual', 'yearly']:
            return salary
        elif freq in ['monthly']:
            return salary * 12
        elif freq in ['bi-weekly', 'biweekly']:
            return salary * 26
        elif freq in ['weekly']:
            return salary * 52
        else:
            # Fallback assuming annual if empty or unknown
            return salary
            
    df_out['annual_salary'] = df_out.apply(annualize, axis=1)
    
    # Convert to USD
    def to_usd(row):
        salary = row['annual_salary']
        curr = str(row.get('currency', 'USD')).upper().strip()
        
        if pd.isna(salary):
            return np.nan
            
        rate = EXCHANGE_RATES_TO_USD.get(curr, 1.0)
        return salary * rate

    df_out['annual_salary_usd'] = df_out.apply(to_usd, axis=1)
    
    return df_out

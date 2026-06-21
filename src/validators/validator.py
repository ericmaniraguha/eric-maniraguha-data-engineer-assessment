import pandas as pd
import logging

logger = logging.getLogger(__name__)

def validate_data_quality(df: pd.DataFrame) -> dict:
    """
    Validates the Golden Employee Dataset for data quality issues.
    Returns a dictionary of quality metrics.
    """
    logger.info("Running data quality validation...")
    
    if df.empty:
        return {"error": "Dataset is empty."}
        
    quality_report = {
        "total_records": len(df),
        "missing_email_count": int(df['email'].isna().sum()) if 'email' in df.columns else len(df),
        "missing_department_count": int(df['department'].isna().sum()) if 'department' in df.columns else len(df),
        "missing_hire_date_count": int(df['hire_date'].isna().sum()) if 'hire_date' in df.columns else len(df),
        "duplicate_count": int(df['is_duplicate'].sum()) if 'is_duplicate' in df.columns else 0
    }
    
    # Calculate percentages
    quality_report['missing_email_pct'] = round((quality_report['missing_email_count'] / quality_report['total_records']) * 100, 2)
    quality_report['missing_department_pct'] = round((quality_report['missing_department_count'] / quality_report['total_records']) * 100, 2)
    
    # Log warnings for severe quality issues
    if quality_report['missing_email_pct'] > 5.0:
        logger.warning(f"High missing email rate: {quality_report['missing_email_pct']}%")
        
    logger.info("Data quality validation complete.")
    return quality_report

def generate_quality_report(report_dict: dict) -> pd.DataFrame:
    """Converts the quality report dict into a simple DataFrame for reporting purposes."""
    return pd.DataFrame([report_dict])

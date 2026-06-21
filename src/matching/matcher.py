import pandas as pd
import logging

logger = logging.getLogger(__name__)

def flag_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identifies duplicate records based on email or exact name matching.
    Adds an 'is_duplicate' boolean column.
    """
    if df.empty:
        return df
        
    logger.info("Flagging duplicate employees...")
    df_out = df.copy()
    
    # Fill NA to avoid matching NAs incorrectly
    df_out['email'] = df_out['email'].fillna('')
    df_out['first_name'] = df_out['first_name'].fillna('')
    df_out['last_name'] = df_out['last_name'].fillna('')
    
    # Exact email duplicates
    email_dups = df_out.duplicated(subset=['email'], keep=False) & (df_out['email'] != '')
    
    # Exact name duplicates (First + Last)
    name_dups = df_out.duplicated(subset=['first_name', 'last_name'], keep=False) & (df_out['first_name'] != '')
    
    df_out['is_duplicate'] = email_dups | name_dups
    
    num_dups = df_out['is_duplicate'].sum()
    logger.info(f"Found {num_dups} potential duplicate records.")
    
    return df_out

def detect_ghost_employees(golden_df: pd.DataFrame, payroll_df: pd.DataFrame, benefits_df: pd.DataFrame) -> pd.DataFrame:
    """
    Cross-references active employees against payroll and benefits data.
    Employees present in payroll/benefits but not in the golden record are flagged as ghosts.
    Returns a DataFrame containing only the ghost employee records.
    """
    logger.info("Detecting ghost employees...")
    
    if golden_df.empty:
        logger.warning("Golden employee dataset is empty. Cannot detect ghosts.")
        return pd.DataFrame()
        
    # Get standard set of valid employee IDs
    valid_ids = set(golden_df['employee_id'].astype(str).unique())
    
    ghosts = []
    
    # Check Payroll
    if not payroll_df.empty:
        payroll_df['employee_id'] = payroll_df['employee_id'].astype(str)
        payroll_ghosts = payroll_df[~payroll_df['employee_id'].isin(valid_ids)].copy()
        if not payroll_ghosts.empty:
            payroll_ghosts['ghost_source'] = 'Payroll'
            ghosts.append(payroll_ghosts)
            
    # Check Benefits
    if not benefits_df.empty:
        benefits_df['employee_id'] = benefits_df['employee_id'].astype(str)
        benefits_ghosts = benefits_df[~benefits_df['employee_id'].isin(valid_ids)].copy()
        if not benefits_ghosts.empty:
            benefits_ghosts['ghost_source'] = 'Benefits'
            ghosts.append(benefits_ghosts)
            
    if ghosts:
        ghost_df = pd.concat(ghosts, ignore_index=True)
        # Deduplicate ghosts if they appear in both payroll and benefits
        ghost_df = ghost_df.drop_duplicates(subset=['employee_id'])
        logger.warning(f"Detected {len(ghost_df)} ghost employees.")
        return ghost_df
    else:
        logger.info("No ghost employees detected.")
        return pd.DataFrame()

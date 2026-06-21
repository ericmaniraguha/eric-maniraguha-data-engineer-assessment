import pytest
import pandas as pd
from src.matching.matcher import flag_duplicates, detect_ghost_employees

def test_flag_duplicates():
    # Setup
    data = {
        'employee_id': ['1', '2', '3', '4'],
        'first_name': ['John', 'John', 'Jane', 'Jane'],
        'last_name': ['Doe', 'Doe', 'Smith', 'Doe'],
        'email': ['jdoe@example.com', 'jdoe@example.com', 'jsmith@example.com', 'jane.doe@example.com']
    }
    df = pd.DataFrame(data)
    
    # Execute
    result_df = flag_duplicates(df)
    
    # Assert
    # Rows 0 and 1 are exact duplicates by email and name
    assert 'is_duplicate' in result_df.columns
    assert result_df.loc[result_df['employee_id'] == '1', 'is_duplicate'].iloc[0] == True
    assert result_df.loc[result_df['employee_id'] == '2', 'is_duplicate'].iloc[0] == True
    assert result_df.loc[result_df['employee_id'] == '3', 'is_duplicate'].iloc[0] == False
    assert result_df.loc[result_df['employee_id'] == '4', 'is_duplicate'].iloc[0] == False

def test_detect_ghost_employees():
    # Setup
    golden_df = pd.DataFrame({
        'employee_id': ['1', '2']
    })
    
    payroll_df = pd.DataFrame({
        'employee_id': ['1', '3'], # 3 is a ghost
        'annual_salary_usd': [100000, 50000]
    })
    
    benefits_df = pd.DataFrame({
        'employee_id': ['2', '4'] # 4 is a ghost
    })
    
    # Execute
    ghosts_df = detect_ghost_employees(golden_df, payroll_df, benefits_df)
    
    # Assert
    assert not ghosts_df.empty
    assert len(ghosts_df) == 2
    ghost_ids = ghosts_df['employee_id'].tolist()
    assert '3' in ghost_ids
    assert '4' in ghost_ids
    assert '1' not in ghost_ids
    assert '2' not in ghost_ids

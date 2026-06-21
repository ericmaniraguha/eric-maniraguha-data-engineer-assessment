import pytest
import pandas as pd
from src.transformers.normalizer import standardize_departments, normalize_salaries

def test_standardize_departments():
    # Setup
    data = {'department': ['hr', 'engineering', 'eng', 'marketing', 'mkt', 'unknown']}
    df = pd.DataFrame(data)
    
    # Execute
    result_df = standardize_departments(df, col_name='department')
    
    # Assert
    assert result_df['department'].iloc[0] == 'Human Resources'
    assert result_df['department'].iloc[1] == 'Engineering'
    assert result_df['department'].iloc[2] == 'Engineering'
    assert result_df['department'].iloc[3] == 'Marketing'
    assert result_df['department'].iloc[4] == 'Marketing'
    assert result_df['department'].iloc[5] == 'Unknown'

def test_normalize_salaries():
    # Setup
    data = {
        'employee_id': ['1', '2', '3'],
        'base_salary': ['$100,000', '50000', '£80000'],
        'pay_frequency': ['annual', 'monthly', 'annual']
    }
    df = pd.DataFrame(data)
    
    # Execute
    result_df = normalize_salaries(df)
    
    # Assert
    assert 'annual_salary_usd' in result_df.columns
    # $100k annual -> 100000
    assert result_df['annual_salary_usd'].iloc[0] == 100000.0
    # 50k monthly -> 600000
    assert result_df['annual_salary_usd'].iloc[1] == 600000.0

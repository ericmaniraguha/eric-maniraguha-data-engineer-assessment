import pytest
import pandas as pd
from src.validators.validator import validate_data_quality

def test_validate_data_quality():
    # Setup
    data = {
        'employee_id': ['1', '2', '3'],
        'email': ['test1@test.com', None, 'test3@test.com'],
        'department': ['Engineering', 'Marketing', None],
        'hire_date': ['2020-01-01', '2021-01-01', '2022-01-01']
    }
    df = pd.DataFrame(data)
    
    # Execute
    report = validate_data_quality(df)
    
    # Assert
    assert 'missing_email_count' in report
    assert report['missing_email_count'] == 1  # 1 missing email
    assert 'missing_department_count' in report
    assert report['missing_department_count'] == 1  # 1 missing department
    assert 'missing_hire_date_count' in report
    assert report['missing_hire_date_count'] == 0  # 0 missing hire dates

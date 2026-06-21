# HR Data Pipeline: Executive Summary

## Overview
The HR Data Pipeline successfully consolidated records from the GlobalTech HRIS, AcquiredCo API, Payroll, and Benefits systems.

## Key Metrics
- **Total Unified Employee Records (Golden Dataset):** 26044
- **Potential Duplicates Detected:** 24624
- **Ghost Employees Identified:** 30

## Data Quality Summary
- **Missing Emails:** 0.0%
- **Missing Departments:** 0.31%

## Visualizations
The following visualizations were generated in the reports directory:
- `headcount_by_department.png`
- `avg_salary_by_department.png`
- `headcount_by_country.png`

## Next Steps
1. Review the `30` ghost employees listed in `ghost_employees_report.csv` to ensure no unauthorized payroll/benefits are active.
2. Review the `golden_employee_dataset.csv` and filter by `is_duplicate = True` to resolve the `24624` potential duplicate records.

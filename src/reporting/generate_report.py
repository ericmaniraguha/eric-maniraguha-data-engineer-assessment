import os
import logging
import pandas as pd

logger = logging.getLogger(__name__)

def create_summary_report(golden_df: pd.DataFrame, ghost_df: pd.DataFrame, quality_report: dict, output_dir: str):
    """
    Generates a high-level Markdown summary report of the HR Data Pipeline run.
    """
    logger.info("Generating pipeline summary report...")
    os.makedirs(output_dir, exist_ok=True)
    
    report_path = os.path.join(output_dir, 'pipeline_summary_report.md')
    
    total_employees = len(golden_df)
    total_ghosts = len(ghost_df) if ghost_df is not None and not ghost_df.empty else 0
    total_duplicates = quality_report.get('duplicate_count', 0)
    
    missing_email_pct = quality_report.get('missing_email_pct', 0)
    missing_dept_pct = quality_report.get('missing_department_pct', 0)
    
    md_content = f"""# HR Data Pipeline: Executive Summary

## Overview
The HR Data Pipeline successfully consolidated records from the GlobalTech HRIS, AcquiredCo API, Payroll, and Benefits systems.

## Key Metrics
- **Total Unified Employee Records (Golden Dataset):** {total_employees}
- **Potential Duplicates Detected:** {total_duplicates}
- **Ghost Employees Identified:** {total_ghosts}

## Data Quality Summary
- **Missing Emails:** {missing_email_pct}%
- **Missing Departments:** {missing_dept_pct}%

## Visualizations
The following visualizations were generated in the reports directory:
- `headcount_by_department.png`
- `avg_salary_by_department.png`
- `headcount_by_country.png`

## Next Steps
1. Review the `{total_ghosts}` ghost employees listed in `ghost_employees_report.csv` to ensure no unauthorized payroll/benefits are active.
2. Review the `golden_employee_dataset.csv` and filter by `is_duplicate = True` to resolve the `{total_duplicates}` potential duplicate records.
"""
    
    try:
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        logger.info(f"Summary report generated at {report_path}")
    except Exception as e:
        logger.error(f"Failed to write summary report: {e}")

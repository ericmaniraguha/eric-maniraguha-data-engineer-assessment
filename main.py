import os
import sys
import logging
import pandas as pd

from src.extract.extractor import extract_zip_file, copy_extracted_files
from src.loaders.data_loaders import load_all_raw_data
from src.transformers.harmonizer import harmonize_employee_data
from src.transformers.normalizer import standardize_departments, normalize_salaries
from src.matching.matcher import flag_duplicates, detect_ghost_employees
from src.validators.validator import validate_data_quality, generate_quality_report

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_INCOMING_DIR = os.path.join(BASE_DIR, 'data', 'incoming')
DATA_RAW_DIR = os.path.join(BASE_DIR, 'data', 'raw')
DATA_OUTPUT_DIR = os.path.join(BASE_DIR, 'data', 'output')
REPORTS_DIR = os.path.join(BASE_DIR, 'reports')

def ensure_directories():
    os.makedirs(DATA_OUTPUT_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)

def main():
    logger.info("Starting HR Data Pipeline")
    ensure_directories()
    
    print("")
    print("-" * 50)
    print("PHASE 1: Extraction")
    print("-" * 50)
    sys.stdout.flush()
    zip_source = r"C:\Users\ericm\OneDrive\Documents\Data\Data.zip"
    extracted_source_dir = r"C:\Users\ericm\OneDrive\Documents\Data\Data"
    
    if not os.path.exists(zip_source) and not os.path.exists(extracted_source_dir):
        logger.warning(f"{zip_source} and {extracted_source_dir} not found, checking local incoming directory.")
        zip_source = os.path.join(DATA_INCOMING_DIR, "Data.zip")
        
    if os.path.exists(zip_source):
        try:
            extract_zip_file(zip_source, DATA_RAW_DIR)
        except Exception as e:
            logger.error(f"Error during extraction: {e}")
    elif os.path.exists(extracted_source_dir):
        try:
            copy_extracted_files(extracted_source_dir, DATA_RAW_DIR)
        except Exception as e:
            logger.error(f"Error during copying: {e}")
    else:
        logger.error("Source data not found.")
        return
        
    print("")
    print("-" * 50)
    print("PHASE 2: Loading")
    print("-" * 50)
    sys.stdout.flush()
    datasets = load_all_raw_data(DATA_RAW_DIR)
    
    print("")
    print("-" * 50)
    print("PHASE 3: Transformation")
    print("-" * 50)
    sys.stdout.flush()
    golden_df = harmonize_employee_data(datasets)
    
    if golden_df.empty:
        logger.error("Golden DataFrame is empty. Pipeline aborted.")
        return
        
    # 3b. Standardization
    golden_df = standardize_departments(golden_df, col_name='department')
    
    payroll_df = datasets.get('payroll_data', pd.DataFrame())
    if not payroll_df.empty:
        payroll_df = normalize_salaries(payroll_df)
        payroll_df['employee_id'] = payroll_df['employee_id'].astype(str)
        # Merge payroll data into the golden dataset to make it available for visualizations
        golden_df = golden_df.merge(
            payroll_df[['employee_id', 'annual_salary_usd', 'bonus_target_pct']],
            on='employee_id',
            how='left'
        )
        
    benefits_df = datasets.get('benefits_enrollment', pd.DataFrame())
    
    print("")
    print("-" * 50)
    print("PHASE 4: Matching & Validation")
    print("-" * 50)
    sys.stdout.flush()
    golden_df = flag_duplicates(golden_df)
    
    # 4b. Ghost Detection
    ghosts_df = detect_ghost_employees(golden_df, payroll_df, benefits_df)
    
    # 4c. Data Quality Validation
    quality_report = validate_data_quality(golden_df)
    quality_df = generate_quality_report(quality_report)
    
    print("")
    print("-" * 50)
    print("PHASE 5: Output & Reporting")
    print("-" * 50)
    sys.stdout.flush()
    from src.reporting.visualization import generate_visualizations
    from src.reporting.generate_report import create_summary_report
    
    golden_path = os.path.join(DATA_OUTPUT_DIR, 'golden_employee_dataset.csv')
    golden_df.to_csv(golden_path, index=False)
    logger.info(f"Golden dataset saved to {golden_path}")
    
    if not ghosts_df.empty:
        ghosts_path = os.path.join(REPORTS_DIR, 'ghost_employees_report.csv')
        ghosts_df.to_csv(ghosts_path, index=False)
        logger.info(f"Ghost employees report saved to {ghosts_path}")
        
    quality_path = os.path.join(REPORTS_DIR, 'data_quality_report.csv')
    quality_df.to_csv(quality_path, index=False)
    logger.info(f"Quality report saved to {quality_path}")
    
    # Generate Visualizations
    generate_visualizations(golden_df, REPORTS_DIR)
    
    # Generate Summary Markdown Report
    create_summary_report(golden_df, ghosts_df, quality_report, REPORTS_DIR)
    
    sys.stdout.flush()
    print("")
    print("-" * 50)
    print("HR Data Pipeline Complete!")
    print("-" * 50)
    print("OUTPUT FILES GENERATED:")
    print(f" - {golden_path}")
    if not ghosts_df.empty:
        print(f" - {ghosts_path}")
    print(f" - {quality_path}")
    print(f" - {os.path.join(REPORTS_DIR, 'headcount_by_department.png')}")
    print(f" - {os.path.join(REPORTS_DIR, 'avg_salary_by_department.png')}")
    print(f" - {os.path.join(REPORTS_DIR, 'headcount_by_country.png')}")
    print(f" - {os.path.join(REPORTS_DIR, 'salary_distribution.png')}")
    print(f" - {os.path.join(REPORTS_DIR, 'salary_vs_bonus.png')}")
    print(f" - {os.path.join(REPORTS_DIR, 'pipeline_summary_report.md')}")

if __name__ == "__main__":
    main()

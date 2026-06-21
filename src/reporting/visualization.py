import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import logging
import os

logger = logging.getLogger(__name__)

def generate_visualizations(golden_df: pd.DataFrame, output_dir: str):
    """
    Generates various charts and visualizations from the Golden Employee Dataset.
    Saves the charts as PNG images in the output directory.
    """
    if golden_df.empty:
        logger.warning("Golden DataFrame is empty. Skipping visualizations.")
        return
        
    logger.info("Generating visualization reports...")
    os.makedirs(output_dir, exist_ok=True)
    
    # Set default styling
    sns.set_theme(style="whitegrid")
    
    try:
        # 1. Headcount by Department
        if 'department' in golden_df.columns:
            plt.figure(figsize=(10, 6))
            dept_counts = golden_df['department'].value_counts()
            sns.barplot(x=dept_counts.values, y=dept_counts.index, hue=dept_counts.index, palette="viridis")
            plt.title('Headcount by Department')
            plt.xlabel('Number of Employees')
            plt.ylabel('Department')
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, 'headcount_by_department.png'))
            plt.close()
            
        # 2. Average Salary by Department
        if 'department' in golden_df.columns and 'annual_salary_usd' in golden_df.columns:
            plt.figure(figsize=(10, 6))
            avg_salary = golden_df.groupby('department')['annual_salary_usd'].mean().sort_values(ascending=False)
            sns.barplot(x=avg_salary.values, y=avg_salary.index, hue=avg_salary.index, palette="magma")
            plt.title('Average Annual Salary (USD) by Department')
            plt.xlabel('Average Salary ($)')
            plt.ylabel('Department')
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, 'avg_salary_by_department.png'))
            plt.close()
            
        # 3. Headcount by Country
        if 'country' in golden_df.columns:
            plt.figure(figsize=(10, 6))
            country_counts = golden_df['country'].value_counts()
            sns.barplot(x=country_counts.values, y=country_counts.index, hue=country_counts.index, palette="mako")
            plt.title('Headcount by Country')
            plt.xlabel('Number of Employees')
            plt.ylabel('Country')
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, 'headcount_by_country.png'))
            plt.close()
        # 4. Salary Distribution (Histogram)
        if 'annual_salary_usd' in golden_df.columns:
            plt.figure(figsize=(10, 6))
            sns.histplot(golden_df['annual_salary_usd'].dropna(), bins=30, kde=True, color="purple")
            plt.title('Distribution of Annual Salaries (USD)')
            plt.xlabel('Annual Salary ($)')
            plt.ylabel('Frequency')
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, 'salary_distribution.png'))
            plt.close()
            
        # 5. Salary vs Bonus Target (Scatter)
        if 'annual_salary_usd' in golden_df.columns and 'bonus_target_pct' in golden_df.columns:
            plt.figure(figsize=(10, 6))
            sns.scatterplot(data=golden_df, x='annual_salary_usd', y='bonus_target_pct', alpha=0.6, color="teal")
            plt.title('Annual Salary vs Bonus Target %')
            plt.xlabel('Annual Salary (USD)')
            plt.ylabel('Bonus Target (%)')
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, 'salary_vs_bonus.png'))
            plt.close()

        logger.info("Visualizations successfully generated.")
    except Exception as e:
        logger.error(f"Error generating visualizations: {e}")

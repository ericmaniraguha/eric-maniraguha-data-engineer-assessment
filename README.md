# HR Data Integration Pipeline

## Overview

GlobalTech Corp recently acquired AcquiredCo, a 3,000-person software company. As part of the post-acquisition integration process, HR leadership requires a unified and reliable employee dataset to support workforce planning, payroll migration, benefits verification, and compliance reporting.

This project implements a production-oriented Python data pipeline that ingests employee data from multiple disconnected systems, standardizes and integrates the records, identifies data quality issues, and produces a clean, analysis-ready employee dataset along with supporting reports.

---

# Business Objectives

The unified employee dataset supports the following critical business functions:

* Day 1 workforce integration planning
* Benefits enrollment eligibility verification
* Payroll migration to the consolidated platform
* Compliance and regulatory reporting
* Organizational workforce analysis

---

# Data Sources

| Source System     | Format | Description                                   |
| ----------------- | ------ | --------------------------------------------- |
| GlobalTech HRIS   | CSV    | Employee master records from Workday          |
| AcquiredCo HRIS   | JSON   | Employee records exported from BambooHR       |
| Payroll System    | XLSX   | Employee compensation and payroll information |
| Benefits Provider | XML    | Benefits enrollment information               |

---

# Key Integration Challenges

The pipeline addresses several real-world data integration challenges:

### 1. Overlapping Employee IDs

GlobalTech and AcquiredCo use overlapping employee ID ranges. Identical IDs across systems do not necessarily represent the same employee.

**Solution**

* Create namespaced identifiers (e.g., GT_1001, AC_1001)
* Generate unique employee identifiers for the unified dataset

### 2. Mixed Currencies

Payroll data contains salaries in multiple currencies:

* USD
* EUR
* GBP

**Solution**

* Convert all salaries to USD
* Store compensation as annual salary in a single currency

### 3. Mixed Pay Frequencies

Salary records may be:

* Annual
* Monthly
* Bi-weekly

**Solution**

* Normalize all compensation values to annual salary before analysis

### 4. Department Taxonomy Mismatch

GlobalTech uses department codes while AcquiredCo uses department names.

**Solution**

* Implement a unified department taxonomy
* Document all department mappings

### 5. Ghost Employees

Payroll records may exist without corresponding HR records.

**Solution**

* Detect and isolate unmatched payroll records
* Exclude them from the Golden Employee Dataset
* Generate a dedicated Ghost Employee Report

### 6. Probabilistic Duplicate Detection

Some employees (particularly contractors) may appear in multiple systems.

**Solution**

* Apply fuzzy matching using RapidFuzz
* Generate candidate matches for HR review
* No automatic merging of records

---

# Pipeline Architecture

The pipeline follows a modular Extract–Transform–Validate–Report workflow.

```text
Data.zip
   |
   v
Extract Source Files
   |
   +----------------------------+
   |            |              |
   v            v              v
 CSV         JSON           XML/XLSX
   |            |              |
   +------------+--------------+
                |
                v
        Data Standardization
                |
                v
       Schema Harmonization
                |
                v
      Salary Normalization
                |
                v
    Department Standardization
                |
                v
     Duplicate Detection
                |
                v
    Ghost Employee Detection
                |
                v
      Data Quality Validation
                |
                v
      Golden Employee Dataset
                |
      +---------+----------+
      |         |          |
      v         v          v
 Ghost    Match Review   Quality
 Report      Report      Report
                |
                v
      Visualization Report
```

---

# Project Structure

```text
hr_data_pipeline/

├── data/
│   ├── incoming/
│   │   └── Data.zip
│   │
│   ├── raw/
│   ├── processed/
│   └── output/
│
├── docs/
│   ├── architecture.md
│   ├── schema_mapping.md
│   ├── assumptions.md
│   └── data_dictionary.md
│
├── reports/
│
├── src/
│   ├── extract/
│   ├── loaders/
│   ├── transformers/
│   ├── matching/
│   ├── validators/
│   └── reporting/
│
├── tests/
│
├── requirements.txt
├── README.md
└── main.py
```

---

# Processing Workflow

## Step 1: Data Extraction

* Validate ZIP archive
* Extract source files into the raw data layer
* Log extraction results

## Step 2: Data Ingestion

* Load CSV, JSON, Excel, and XML files
* Handle malformed records without stopping the pipeline
* Log ingestion issues

## Step 3: Schema Harmonization

* Map all source fields into a unified employee schema
* Standardize column names and formats

## Step 4: Data Cleaning

* Normalize names
* Standardize email addresses
* Format dates consistently
* Handle missing values

## Step 5: Compensation Normalization

* Convert all compensation to annual salary
* Convert all salaries to USD

## Step 6: Department Standardization

* Map source-specific department identifiers to a common taxonomy

## Step 7: Duplicate Detection

* Apply fuzzy matching algorithms
* Generate candidate records for manual review

## Step 8: Ghost Employee Detection

* Identify payroll records without HR matches
* Produce a dedicated investigation report

## Step 9: Data Quality Validation

* Validate completeness
* Validate uniqueness
* Validate consistency
* Validate business rules

## Step 10: Reporting and Export

* Generate output datasets
* Generate quality reports
* Generate visualization reports

---

# Output Artifacts

## 1. Golden Employee Dataset

Unified, cleaned, and standardized employee dataset.

Formats:

* Parquet
* CSV

---

## 2. Ghost Employee Report

Contains payroll records with no corresponding HRIS match.

Fields:

* Employee ID
* Employee Name
* Salary
* Flag Reason

---

## 3. Probable Match Review File

Contains fuzzy matching candidates for HR review.

Fields:

* Record A ID
* Record B ID
* Similarity Score
* Hire Date Difference
* Recommended Action

---

## 4. Data Quality Report

Provides validation results including:

* Completeness
* Uniqueness
* Consistency
* Validity

---

## 5. Visualization Report

Professional charts covering:

* Headcount by Department
* Geographic Distribution
* Compensation Distribution
* Employee Tenure
* Benefits Enrollment

All charts generated at 300 DPI.

---

# Technologies Used

* Python
* Pandas
* NumPy
* OpenPyXL
* lxml
* RapidFuzz
* Matplotlib

---

# Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Pipeline

Execute the complete pipeline:

```bash
python main.py
```

---

# Assumptions

* Currency conversion uses predefined exchange rates.
* Payroll data is considered the authoritative source for compensation.
* Benefits data is only available for GlobalTech employees.
* Potential duplicate records require human review before consolidation.
* Source files are provided through the Data.zip package.

---

# Future Enhancements

Although orchestration frameworks are excluded by the assignment constraints, the pipeline is designed to support future migration to:

* Apache Airflow
* Docker-based deployment
* Automated CI/CD pipelines
* Data quality monitoring frameworks
* Relational data warehouses

---

# Author

Eric Maniraguha

Data Scientist | Machine Learning Engineer | Data Engineer

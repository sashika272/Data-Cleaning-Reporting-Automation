
# Data Cleaning & Reporting Automation

## Objective
Automate data cleaning and reporting workflows using Python.

## Features
- Missing value identification and handling
- Duplicate record removal
- Text standardization
- Date and numeric validation
- Cleaned CSV export
- Automated Excel report with summary sheets
- City and gender analysis
- Streamlit dashboard and visualizations

## Project Files
- raw_customer_data.csv: Sample dataset with data quality issues
- cleaned_customer_data.csv: Cleaned dataset
- data_cleaning.py: Automated cleaning script
- app.py: Interactive reporting dashboard
- automated_report.xlsx: Excel report
- Data_Cleaning_Reporting.ipynb: Jupyter Notebook
- cleaning_summary.csv: Data cleaning summary

## Run
Install libraries:
pip install -r requirements.txt

Run cleaning:
python data_cleaning.py

Run dashboard:
streamlit run app.py

## Expected Outcome
A repeatable workflow for cleaning customer records and producing useful reports.

Note: The dataset is synthetic and created for academic demonstration.

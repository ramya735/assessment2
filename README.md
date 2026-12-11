# Telecom Customer Churn Analysis

A complete educational analytics project based on the IBM Telco Customer Churn sample dataset.

## Dataset
- Original Kaggle listing: https://www.kaggle.com/datasets/blastchar/telco-customer-churn
- Public IBM source CSV: https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
- Expected raw shape: 7,043 customer rows × 21 columns.
- The dataset describes a fictional telecom provider. `Churn` indicates whether a customer left within the last month.

## Quick start (Python)
```bash
pip install -r requirements.txt
python download_data.py
python analyze.py
```
The script converts `TotalCharges` to numeric, excludes 11 blank/invalid `TotalCharges` records, creates tenure bands and a transparent rule-based risk segment, and exports cleaned data plus summary tables.

## Dashboard
Open `dashboard.html` in Chrome/Edge. Upload `data/Telco-Customer-Churn.csv` (download it using `download_data.py` first). The dashboard works locally in your browser; Plotly and Papa Parse load from public CDNs, so internet is required for the chart libraries.

## SQL
Import `data/telco_clean_segmented.csv` into SQLite as `telco_clean`, then run `sql/churn_analysis.sql`.

## Important interpretation notes
- The commonly cited raw dataset has 7,043 rows, 21 columns and 1,869 churn labels marked Yes (about 26.5%).
- `TotalCharges` is stored as text in the raw file; 11 rows contain blanks (new customers with zero tenure). The Python pipeline converts it to numeric and drops those rows for numeric analyses.
- Churn associations are descriptive, not causal.
- RiskSegment is a transparent rule-based prioritisation score, NOT a trained ML model or a calibrated probability.
- The data is a historical, cross-sectional sample. Do not describe it as a live feed or current telecom customer population.

## Submission checklist
1. Include this ZIP plus the original CSV downloaded from the IBM link.
2. Run the Python pipeline once and retain the generated cleaned CSV and KPI tables.
3. Open dashboard.html, upload the original CSV and take screenshots of the dashboard.
4. Add your name, class, roll number and submission date to the report cover page if required.

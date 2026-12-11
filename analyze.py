"""
Telecom Customer Churn Analysis
Run: pip install -r requirements.txt
     python download_data.py
     python analyze.py
"""
import os, urllib.request
import pandas as pd
import numpy as np

URL = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
os.makedirs("data", exist_ok=True)
path = "data/Telco-Customer-Churn.csv"
if not os.path.exists(path):
    print("Downloading IBM Telco Customer Churn sample...")
    urllib.request.urlretrieve(URL, path)
df = pd.read_csv(path)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna(subset=["TotalCharges"]).copy()
df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)
df["TenureBand"] = pd.cut(df["tenure"], bins=[-1,12,24,48,72],
                           labels=["0-12 months","13-24 months","25-48 months","49-72 months"])
# Transparent rule-based risk score: descriptive prioritisation, NOT a calibrated probability.
df["RiskScore"] = (
    (df["Contract"] == "Month-to-month").astype(int)*35 +
    (df["tenure"] <= 12).astype(int)*25 +
    (df["PaymentMethod"] == "Electronic check").astype(int)*15 +
    (df["InternetService"] == "Fiber optic").astype(int)*10 +
    (df["TechSupport"] == "No").astype(int)*10 +
    (df["OnlineSecurity"] == "No").astype(int)*5
)
df["RiskSegment"] = pd.cut(df["RiskScore"], [-1,29,59,100],
                            labels=["Low","Medium","High"])
df.to_csv("data/telco_clean_segmented.csv", index=False)

def rate_table(col):
    return (df.groupby(col, observed=False)
              .agg(Customers=("ChurnFlag","size"), Churners=("ChurnFlag","sum"),
                   ChurnRate=("ChurnFlag","mean"))
              .assign(ChurnRate=lambda x: (100*x.ChurnRate).round(2))
              .reset_index().sort_values("ChurnRate", ascending=False))

for col in ["Contract","TenureBand","PaymentMethod","InternetService","TechSupport","OnlineSecurity","RiskSegment"]:
    rate_table(col).to_csv(f"reports/churn_by_{col.lower()}.csv", index=False)

summary = pd.DataFrame([{
    "Customers":len(df), "Churners":int(df.ChurnFlag.sum()),
    "Retained":int((1-df.ChurnFlag).sum()),
    "ChurnRatePct":round(100*df.ChurnFlag.mean(),2),
    "AverageTenureMonths":round(df.tenure.mean(),2),
    "AverageMonthlyCharges":round(df.MonthlyCharges.mean(),2),
    "MedianMonthlyCharges":round(df.MonthlyCharges.median(),2)
}])
summary.to_csv("reports/kpi_summary.csv", index=False)
print(summary.to_string(index=False))
print("\\nTop churn-rate groups by contract:")
print(rate_table("Contract").to_string(index=False))
print("\\nTop churn-rate groups by payment:")
print(rate_table("PaymentMethod").to_string(index=False))
print("\\nRisk segments:")
print(rate_table("RiskSegment").to_string(index=False))
print("\\nNOTE: group differences are associations, not proof of cause.")

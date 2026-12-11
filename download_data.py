import os, urllib.request
os.makedirs("data",exist_ok=True)
url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
out = "data/Telco-Customer-Churn.csv"
if not os.path.exists(out):
    urllib.request.urlretrieve(url,out)
print("Dataset ready:",out)

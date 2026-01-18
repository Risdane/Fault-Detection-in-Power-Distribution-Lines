
import pandas as pd
import joblib
from sklearn.metrics import classification_report

df = pd.read_csv("processed_fault_data.csv")
X = df.drop(columns=["Fault_Type"])
y = df["Fault_Type"]

rf = joblib.load("random_forest_fault_model.pkl")
svm = joblib.load("svm_fault_model.pkl")

rf_report = classification_report(y, rf.predict(X), output_dict=True)
svm_report = classification_report(y, svm.predict(X), output_dict=True)

pd.DataFrame(rf_report).transpose().to_csv("classification_metrics_random_forest.csv")
pd.DataFrame(svm_report).transpose().to_csv("classification_metrics_svm.csv")

print("Metrics saved.")

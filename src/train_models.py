
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv("processed_fault_data.csv")
X = df.drop(columns=["Fault_Type"])
y = df["Fault_Type"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

rf = RandomForestClassifier(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)

svm = SVC(kernel="rbf", C=10, gamma="scale")
svm.fit(X_train, y_train)

joblib.dump(rf, "random_forest_fault_model.pkl")
joblib.dump(svm, "svm_fault_model.pkl")

print("RF Accuracy:", accuracy_score(y_test, rf.predict(X_test)))
print("SVM Accuracy:", accuracy_score(y_test, svm.predict(X_test)))

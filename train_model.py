import pandas as pd
import zipfile
import requests
import joblib
import os

from io import BytesIO
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

url = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
response = requests.get(url)
response.raise_for_status()

zip_file = zipfile.ZipFile(BytesIO(response.content))
df = pd.read_csv(zip_file.open("hour.csv"))

data = df[["hr", "weekday", "holiday", "cnt"]].dropna().copy()
data["high_demand"] = (data["cnt"] >= 100).astype(int)

X = data[["hr", "weekday", "holiday"]]
y_reg = data["cnt"]
y_cls = data["high_demand"]

X_train, X_temp, y_train_reg, y_temp_reg, y_train_cls, y_temp_cls = train_test_split(
    X, y_reg, y_cls, test_size=0.40, random_state=42, stratify=y_cls
)

X_val, X_test, y_val_reg, y_test_reg, y_val_cls, y_test_cls = train_test_split(
    X_temp, y_temp_reg, y_temp_cls, test_size=0.50, random_state=42, stratify=y_temp_cls
)

reg_model = LinearRegression()
reg_model.fit(X_train, y_train_reg)

baseline = DummyRegressor(strategy="median")
baseline.fit(X_train, y_train_reg)

print("Linear Regression Validation MAE:", mean_absolute_error(y_val_reg, reg_model.predict(X_val)))
print("Baseline Validation MAE:", mean_absolute_error(y_val_reg, baseline.predict(X_val)))

models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000))
    ]),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "SVM": Pipeline([
        ("scaler", StandardScaler()),
        ("model", SVC())
    ])
}

for name, model in models.items():
    model.fit(X_train, y_train_cls)
    pred = model.predict(X_val)
    print(name, "Precision:", precision_score(y_val_cls, pred),
          "Recall:", recall_score(y_val_cls, pred),
          "F1:", f1_score(y_val_cls, pred))

best_model = models["Random Forest"]
test_predictions = best_model.predict(X_test)

print("\nRandom Forest Test Accuracy:", accuracy_score(y_test_cls, test_predictions))
print(classification_report(y_test_cls, test_predictions))
print("Confusion Matrix:\n", confusion_matrix(y_test_cls, test_predictions))
print("Regression Test MAE:", mean_absolute_error(y_test_reg, reg_model.predict(X_test)))

os.makedirs("model", exist_ok=True)

bundle = {
    "regression_model": reg_model,
    "classification_model": best_model,
    "features": ["hr", "weekday", "holiday"],
    "cutoff": 100,
    "units": "rentals per hour",
    "class_labels": {0: "Normal Demand", 1: "High Demand"}
}

joblib.dump(bundle, "model/models.joblib")
print("\nModels saved successfully in model/models.joblib")

import json
from pathlib import Path

import joblib
import numpy as np
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.preprocessing import StandardScaler
from sklearn.svm import OneClassSVM

from explore_har import ACTIVITIES

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "ml" / "data" / "processed" / "features.npz"
MODEL_DIR = ROOT / "ml" / "models"

NORMAL = [1, 4, 5, 6]
UNUSUAL = [2, 3]

d = np.load(DATA)
F_train, y_train = d["F_train"], d["y_train"]
F_test, y_test = d["F_test"], d["y_test"]

X_normal = F_train[np.isin(y_train, NORMAL)]
scaler = StandardScaler().fit(X_normal)
model = OneClassSVM(kernel="rbf", gamma="scale", nu=0.05)
model.fit(scaler.transform(X_normal))

Xt = scaler.transform(F_test)
y_true = np.isin(y_test, UNUSUAL).astype(int)
y_pred = (model.predict(Xt) == -1).astype(int)
score = -model.decision_function(Xt)

cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
tn, fp, fn, tp = cm.ravel()
metrics = {
    "accuracy": round(accuracy_score(y_true, y_pred), 4),
    "precision": round(precision_score(y_true, y_pred, zero_division=0), 4),
    "recall": round(recall_score(y_true, y_pred), 4),
    "f1": round(f1_score(y_true, y_pred), 4),
    "fpr": round(fp / (fp + tn), 4),
    "confusion_matrix": cm.tolist(),
}

print("Confusion matrix [[TN, FP], [FN, TP]]:\n", cm)
for k in ["accuracy", "precision", "recall", "f1", "fpr"]:
    print(f"{k:10s} {metrics[k]}")

print("\nShare of windows flagged as unusual, per activity:")
for code, name in ACTIVITIES.items():
    m = y_test == code
    print(f"  {name:20s} flagged {y_pred[m].mean():.2%}   mean score {score[m].mean():.3f}")

MODEL_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump({"scaler": scaler, "model": model}, MODEL_DIR / "ocsvm.pkl")

path = MODEL_DIR / "metrics.json"
all_metrics = json.loads(path.read_text()) if path.exists() else {}
all_metrics["One-Class SVM"] = metrics
path.write_text(json.dumps(all_metrics, indent=2))
print("\nSaved. Models in metrics.json:", list(all_metrics.keys()))
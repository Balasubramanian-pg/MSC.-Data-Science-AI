import time
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.neighbors import KNeighborsClassifier

np.random.seed(42)
N_tr = 88416
D = 20
X_tr = np.random.randn(N_tr, D).astype(np.float32)
y_tr = pd.Series(np.random.binomial(1, 0.20, N_tr))
X_te = np.random.randn(22105, D).astype(np.float32)
y_te = pd.Series(np.random.binomial(1, 0.20, 22105))

t0 = time.time()
# Stratified subsample for CV search
cv_idx, _ = train_test_split(
    np.arange(N_tr), train_size=12000, stratify=y_tr, random_state=42
)
X_cv = X_tr[cv_idx]
y_cv = y_tr.iloc[cv_idx]

cv_knn = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
k_values = [1, 3, 5, 7, 9, 11]

for k in k_values:
    clf = KNeighborsClassifier(n_neighbors=k, weights="uniform", metric="euclidean", n_jobs=1)
    res = cross_validate(clf, X_cv, y_cv, cv=cv_knn, scoring=["accuracy", "f1", "roc_auc"], n_jobs=1)
    print(f"k={k}: Val F1 = {res['test_f1'].mean():.4f}")

# E5 configs
configs = [
    {"k": 7, "metric": "euclidean", "weights": "uniform"},
    {"k": 7, "metric": "euclidean", "weights": "distance"},
    {"k": 7, "metric": "manhattan", "weights": "uniform"},
    {"k": 11, "metric": "euclidean", "weights": "uniform"},
    {"k": 11, "metric": "manhattan", "weights": "distance"}
]
for cfg in configs:
    clf = KNeighborsClassifier(n_neighbors=cfg["k"], metric=cfg["metric"], weights=cfg["weights"], n_jobs=1)
    res = cross_validate(clf, X_cv, y_cv, cv=cv_knn, scoring=["accuracy", "f1", "roc_auc"], n_jobs=1)
    print(f"Config {cfg}: Val F1 = {res['test_f1'].mean():.4f}")

# Fit on 25k rows for test evaluation
fit_idx, _ = train_test_split(
    np.arange(N_tr), train_size=25000, stratify=y_tr, random_state=42
)
final_clf = KNeighborsClassifier(n_neighbors=11, metric="manhattan", weights="uniform", n_jobs=1)
final_clf.fit(X_tr[fit_idx], y_tr.iloc[fit_idx])
probs = final_clf.predict_proba(X_te)[:, 1]
print(f"Total time elapsed: {time.time() - t0:.2f}s")

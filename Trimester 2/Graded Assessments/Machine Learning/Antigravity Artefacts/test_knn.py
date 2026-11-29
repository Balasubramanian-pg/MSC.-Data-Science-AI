import time
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.neighbors import KNeighborsClassifier

if __name__ == "__main__":
    np.random.seed(42)
    X_cv = np.random.randn(15000, 20).astype(np.float32)
    y_cv = pd.Series(np.random.binomial(1, 0.20, 15000))

    t0 = time.time()
    cv_knn = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
    for k in [1, 3, 5, 7, 9, 11]:
        clf = KNeighborsClassifier(n_neighbors=k, weights="uniform", metric="euclidean")
        res = cross_validate(clf, X_cv, y_cv, cv=cv_knn, scoring=["accuracy", "f1", "roc_auc"], n_jobs=-1)
        print(f"k={k}: Val F1 = {res['test_f1'].mean():.4f}")
    print(f"Done in {time.time() - t0:.2f} seconds!")

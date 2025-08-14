import os, joblib, numpy as np
from typing import Optional, Dict
from sklearn.ensemble import IsolationForest

class AnomalyModel:
    def __init__(self, model_path: str = "models/isoforest.joblib", threshold: float = -0.35):
        self.model_path = model_path
        self.threshold = threshold
        self._clf: Optional[IsolationForest] = None
        self._load_or_init()

    def _load_or_init(self):
        if os.path.exists(self.model_path):
            self._clf = joblib.load(self.model_path)
        else:
            # Fallback: modelo mínimo para que no explote si aún no entrenaste
            self._clf = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
            X_dummy = np.random.normal(size=(256,16))
            self._clf.fit(X_dummy)

    def score_samples(self, X: np.ndarray):
        return self._clf.score_samples(X)

    def info(self) -> Dict:
        return {"type":"IsolationForest","threshold":self.threshold,"path":self.model_path}
